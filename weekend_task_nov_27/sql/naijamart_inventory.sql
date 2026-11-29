
CREATE DATABASE IF NOT EXISTS naijamart_db;
USE naijamart_db;

CREATE TABLE IF NOT EXISTS products (
    id INT NOT NULL AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    description TEXT NOT NULL,
    category VARCHAR(100) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    quantity INT NOT NULL DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_products_name (name),
    CONSTRAINT chk_products_price CHECK (price >= 0),
    CONSTRAINT chk_products_quantity CHECK (quantity >= 0)
);

DESCRIBE products;

INSERT INTO products (name, description, category, price, quantity) VALUES
('Ofada Rice 5kg', 'Locally grown Ofada rice, 5 kilogram bag.', 'Groceries', 18500.00, 24),
('Golden Penny Spaghetti 500g', 'Pack of Nigerian-made durum wheat spaghetti.', 'Groceries', 1200.00, 80),
('Indomie Chicken Noodles 70g', 'Chicken flavour instant noodles, single pack.', 'Groceries', 150.00, 200),
('Power Oil 2.6L', 'Refined vegetable cooking oil in a 2.6 litre bottle.', 'Groceries', 7800.00, 18),
('Peak Milk Powder 400g', 'Fortified full-cream milk powder in a 400 gram tin.', 'Beverages', 6800.00, 35),
('Maltina Can 33cl', 'Non-alcoholic malt drink in a 330 millilitre can.', 'Beverages', 650.00, 120),
('Dudu Osun Black Soap 150g', 'Traditional African black soap bar.', 'Household', 950.00, 9),
('Binatone Standing Fan', '16-inch standing fan with three speed settings.', 'Electronics', 42500.00, 7),
('Oraimo Power Bank 20000mAh', 'Portable 20000mAh power bank with USB charging ports.', 'Electronics', 28500.00, 12),
('Cabin Biscuit 300g', 'Assorted cream biscuits in a family-size pack.', 'Snacks', 1800.00, 55),
('Dettol Antiseptic 250ml', 'Antiseptic liquid for household hygiene.', 'Household', 3200.00, 6),
('Peak Evaporated Milk 170g', 'Evaporated milk in a 170 gram tin.', 'Beverages', 850.00, 90);

SELECT * FROM products;

SELECT name, price, quantity FROM products;

SELECT * FROM products WHERE category = 'Beverages';

SELECT * FROM products WHERE price > 5000.00;

SELECT * FROM products WHERE quantity < 10;

SELECT * FROM products ORDER BY name ASC;

SELECT * FROM products ORDER BY price DESC;

SELECT * FROM products ORDER BY price ASC, name ASC LIMIT 5;

SELECT * FROM products ORDER BY quantity DESC, name ASC LIMIT 3;

UPDATE products SET price = 19200.00 WHERE id = 1;
SELECT * FROM products WHERE id = 1;

UPDATE products SET quantity = 175 WHERE id = 3;
SELECT * FROM products WHERE id = 3;

UPDATE products SET category = 'Confectionery' WHERE id = 10;
SELECT * FROM products WHERE id = 10;

DELETE FROM products WHERE id = 12;

SELECT * FROM products WHERE id = 12;
SELECT * FROM products;
