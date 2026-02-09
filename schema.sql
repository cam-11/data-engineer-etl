-- Create customers table
CREATE TABLE customers (
customer_id SERIAL PRIMARY KEY,
name VARCHAR(100) NOT NULL,
email VARCHAR(255) UNIQUE NOT NULL,
created_at TIMESTAMP DEFAULT NOW()
);
-- Create products table
CREATE TABLE products (
product_id SERIAL PRIMARY KEY,
product_name VARCHAR(200) NOT NULL,
category VARCHAR(50),
price DECIMAL(10, 2) NOT NULL
);
-- Create orders table
CREATE TABLE orders (
order_id SERIAL PRIMARY KEY,
customer_id INT REFERENCES customers(customer_id),
product_id INT REFERENCES products(product_id),
quantity INT NOT NULL,
order_date DATE NOT NULL,
status VARCHAR(20) DEFAULT 'pending'
);


/*Step 1.3: Insert Sample Data
Run the following INSERT statements to populate your tables with test data:*/
-- Insert sample customers
INSERT INTO customers (name, email) VALUES
('Alice Johnson', 'alice@example.com'),
('Bob Smith', 'bob@example.com'),
('Carol Williams', 'carol@example.com'),
('David Brown', 'david@example.com');
-- Insert sample products
INSERT INTO products (product_name, category, price) VALUES
('Wireless Headphones', 'Electronics', 79.99),
('Coffee Maker', 'Appliances', 49.99),
('Running Shoes', 'Sports', 89.99),
('Desk Lamp', 'Home Office', 34.99),
('Yoga Mat', 'Sports', 24.99);
-- Insert sample orders
INSERT INTO orders (customer_id, product_id, quantity, order_date, status) VALUES
(1, 1, 2, '2025-01-05', 'completed'),
(1, 3, 1, '2025-01-10', 'completed'),
(2, 2, 1, '2025-01-08', 'completed'),
(2, 4, 3, '2025-01-15', 'pending'),
(3, 5, 2, '2025-01-12', 'completed'),
(3, 1, 1, '2025-01-18', 'shipped'),
(4, 3, 2, '2025-01-20', 'pending'),
(4, 2, 1, '2025-01-22', 'completed');

