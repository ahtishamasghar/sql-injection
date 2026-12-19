CREATE DATABASE IF NOT EXISTS sqli_lab;
USE sqli_lab;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'worker'
);

INSERT IGNORE INTO users (username, password, role) VALUES
    ('mehak@maindustries.com', 'Mehak@123', 'admin'),
    ('aiman@maindustries.com', 'Aiman@123', 'worker'),
    ('kiran@maindustries.com', 'Kiran@123', 'worker'),
    ('finance@maindustries.com', 'Finance@123', 'finance'),
    ('docs@maindustries.com', 'Docs@123', 'confidential');
