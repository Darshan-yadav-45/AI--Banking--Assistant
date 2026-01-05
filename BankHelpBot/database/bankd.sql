CREATE DATABASE bankdb;
USE bankdb;

-- CUSTOMER TABLE
CREATE TABLE customer (
    cust_id INT PRIMARY KEY,
    name VARCHAR(50),
    kyc_status VARCHAR(10)
);

-- ACCOUNT TABLE
CREATE TABLE account (
    acc_no INT PRIMARY KEY,
    cust_id INT,
    acc_type VARCHAR(20),
    balance DECIMAL(10,2),
    FOREIGN KEY (cust_id) REFERENCES customer(cust_id)
);

-- TRANSACTION TABLE
CREATE TABLE transaction (
    txn_id INT PRIMARY KEY,
    acc_no INT,
    txn_type VARCHAR(10),
    amount DECIMAL(10,2),
    txn_date DATE,
    FOREIGN KEY (acc_no) REFERENCES account(acc_no)
);
INSERT INTO customer VALUES (1, 'Ramesh', 'YES');

INSERT INTO account VALUES (101, 1, 'Savings', 25000);

INSERT INTO transaction VALUES
(1, 101, 'Debit', 500, '2025-01-01'),
(2, 101, 'Credit', 2000, '2025-01-02'),
(3, 101, 'Debit', 1000, '2025-01-03'),
(4, 101, 'Debit', 300, '2025-01-04'),
(5, 101, 'Credit', 1500, '2025-01-05');
