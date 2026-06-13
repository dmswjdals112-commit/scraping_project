CREATE DATABASE IF NOT EXISTS my_scraping_db; 
USE my_scraping_db; 
CREATE TABLE IF NOT EXISTS quotes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    content TEXT NOT NULL
);

INSERT INTO quotes (content) VALUES ('“The world as we have created it is a process of our thinking. It cannot be changed without changing our thinking.”');
INSERT INTO quotes (content) VALUES ('“It is our choices, Harry, that show what we truly are, far more than our abilities.”');
INSERT INTO quotes (content) VALUES ('“There are only two ways to live your life. One is as though nothing is a miracle. The other is as though everything is a miracle.”');
INSERT INTO quotes (content) VALUES ('“The person, be it gentleman or lady, who has not pleasure in a good novel, must be intolerably stupid.”');
INSERT INTO quotes (content) VALUES ('“Imperfection is beauty, madness is genius and it''s better to be absolutely ridiculous than absolutely boring.”');
INSERT INTO quotes (content) VALUES ('“Try not to become a man of success. Rather become a man of value.”');
INSERT INTO quotes (content) VALUES ('“It is better to be hated for what you are than to be loved for what you are not.”');
INSERT INTO quotes (content) VALUES ('“I have not failed. I''ve just found 10,000 ways that won''t work.”');
INSERT INTO quotes (content) VALUES ('“A woman is like a tea bag; you never know how strong it is until it''s in hot water.”');
INSERT INTO quotes (content) VALUES ('“A day without sunshine is like, you know, night.”');
