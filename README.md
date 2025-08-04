# Severless_web_application

## 📌 Project Overview
Develop a secure, scalable, and cost-efficient e-commerce order processing system using 
serverless AWS services, including a proper web-based UI and web application firewall 
(WAF) for protection against common web threats.

### **Key Features**
- ✅ **Static frontend** hosted in **Amazon S3** with **CloudFront CDN**
- ✅ **Serverless backend** using **AWS Lambda** and **Amazon API Gateway (HTTP API)**
- ✅ **Product storage** in **DynamoDB**
- ✅ **Order placement** via Lambda storing in DynamoDB
- ✅ **CORS-enabled APIs** for frontend integration
- ✅ **AWS WAF** to protect CloudFront and API Gateway

- ## 🖥️ Lambda Functions

### **2 GetProducts**
- **Purpose**: Fetches all products from the DynamoDB `Products` table.
- **Flow**:
  1. Lambda scans DynamoDB table.
  2. Converts `Decimal` values to JSON-compatible numbers.
  3. Returns product list to frontend.

### **2 PlaceOrder**
- **Purpose**: Stores user orders into the Orders table.
- **Flow**:
  1. Receives cart items via API Gateway.
  2. Generates a unique orderId.
  3. Saves order details to DynamoDB.
  4. Returns confirmation to frontend.
 
#### 🔐 Security

 **AWS WAF (Web Application Firewall)**
   - Protects CloudFront and API Gateway
   - Blocks:
     - SQL Injection (SQLi)
     - Cross-Site Scripting (XSS)
     - OWASP Top 10 threats
   - Provides logging for allowed and blocked requests

## 🚀 Deployment Steps

### **1️⃣ Frontend (S3 + CloudFront)**
1. Upload `index.html` and static assets to **Amazon S3**
2. Enable **Static Website Hosting** in S3
3. Create a **CloudFront Distribution**:
   - Origin: S3 bucket
   - Enable **HTTPS**
   - Optional: Attach **AWS WAF** to CloudFront for security

---

### **2️⃣ Backend (API Gateway + Lambda + DynamoDB)**
1. Create **DynamoDB Tables**:
   - `Products` → Partition key: `productId` (String)
   - `Orders` → Partition key: `orderId` (String)

2. Create **Lambda Functions**:
   - `GetProducts` → Fetches product list from DynamoDB
   - `PlaceOrder` → Inserts orders into DynamoDB

3. Create an **HTTP API Gateway**:
   - Route `/products` → `GET` → GetProducts Lambda
   - Route `/orders` → `POST` → PlaceOrder Lambda
   - Enable **CORS** for CloudFront domain

4. Attach **Lambda Execution Roles** with:
   - `AWSLambdaBasicExecutionRole`
   - DynamoDB read/write permissions

---

### **3️⃣ Security & Monitoring**
1. Attach **AWS WAF** to CloudFront for:
   - SQLi & XSS protection
   - Rate limiting (Optional)
2. Enable **CloudWatch Logs** for Lambda

---

#### Implementation guide
[📘 Download Serverless_web_application.docx](Serverless_web_application.docx)

*Note: This file is large and cannot be previewed on GitHub but can be downloaded by clicking the link.*
