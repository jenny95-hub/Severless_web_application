import boto3
import json
import uuid
from decimal import Decimal

dynamodb = boto3.resource('dynamodb')
orders_table = dynamodb.Table('Orders')
order_items_table = dynamodb.Table('OrderItems')

def convert_floats(obj):
    if isinstance(obj, float):
        return Decimal(str(obj))
    if isinstance(obj, list):
        return [convert_floats(i) for i in obj]
    if isinstance(obj, dict):
        return {k: convert_floats(v) for k, v in obj.items()}
    return obj

def lambda_handler(event, context):
    try:
        body_str = event.get('body', '{}')
        body = json.loads(body_str)
        items = body.get('items', [])

        order_id = str(uuid.uuid4())

        orders_table.put_item(Item={
            "orderId": order_id,
            "status": "Placed",
            "itemCount": len(items)
        })

        print(f"Received {len(items)} items.")

        for idx, item in enumerate(items):
            print(f"Processing item {idx}: {item}")
            item = convert_floats(item)
            order_items_table.put_item(Item={
                "orderId": order_id,
                "productid": item['productId'],
                "name": item['name'],
                "price": item['price'],
                "quantity": item.get('quantity', Decimal(1))
            })
            print(f"Item {idx} stored successfully.")

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({
                "message": "Order placed successfully!",
                "orderId": order_id
            })
        }

    except Exception as e:
        print("Error:", str(e))
        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({"message": "Failed to place order", "error": str(e)})
        }