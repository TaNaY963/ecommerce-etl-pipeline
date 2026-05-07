-- Create index for faster queries
CREATE INDEX idx_customer ON sales_data(CustomerID);
CREATE INDEX idx_category ON sales_data(ProductCategory);
CREATE INDEX idx_date ON sales_data(TransactionDate);

-- Top customers by revenue
SELECT CustomerID, SUM(Revenue) AS Total_Revenue
FROM sales_data
GROUP BY CustomerID
ORDER BY Total_Revenue DESC;


-- Product category performance
SELECT ProductCategory, SUM(Revenue) AS Total_Revenue
FROM sales_data
GROUP BY ProductCategory
ORDER BY Total_Revenue DESC;


-- Payment method analysis
SELECT PaymentMethod, COUNT(*) AS Total_Transactions
FROM sales_data
GROUP BY PaymentMethod;


-- Revenue by date
SELECT DATE(TransactionDate) AS Date, SUM(Revenue) AS Daily_Revenue
FROM sales_data
GROUP BY Date
ORDER BY Date;