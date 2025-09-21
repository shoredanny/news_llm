# news-parser
a repo for finance news and data project

## new-parser
A jupyter notebook script to scrape finance news from Yahoo finance. I use MySql to store the news headers and text body, the databse schema is database/yahoo_news.mwb (this is "MySql Workbench" schema file, you may have to install MySql workbench first to open it.)
1. python3.12 -m venv env
2. source env/bin/activate
3. pip install -r requirements.txt
4. jupyter notebook

At this stage, you hard coded secuiry ticker and is able to clean download the text body. Next step is to clean up the database schema and store all news article for SP500 tickers.

/secret/secret.json store your database name and password. Once you create your own local db, you should modify it to use your name and password.

## security-data
This is a project to download all SP500 security end of day price and store in a local MySql database. Follow similar steps as new-parser, you should be able to create your local database, and populate it with data from yahoo. 

There are some library dependency issue in data_scrap.ipynb, will fix it soon.


