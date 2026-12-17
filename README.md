# Chai Stall

Chai Stall is a web-based food ordering application developed using Python and Flask. It allows customers to browse available beverages and snacks, place orders, and view recent orders.

## Features

- Browse the available menu.
- View item prices.
- Place orders by entering customer details.
- Calculate order totals automatically.
- Store customer orders in a PostgreSQL database.
- View recently placed orders.

## Technologies Used

- Python
- Flask
- PostgreSQL
- HTML
- CSS
- Git and GitHub

## Project Structure

```text
ChaiStall/
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
└── README.md
```

## Getting Started

Clone the repository:

```bash
git clone https://github.com/anamayasaraogi/ChaiStall.git
cd ChaiStall
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Configure the PostgreSQL database using the following environment variables:

```text
DB_HOST=localhost
DB_NAME=chaistall
DB_USER=chaiuser
DB_PASSWORD=chaipass
DB_PORT=5432
```

Run the application:

```bash
python app.py
```

Open your browser and visit:

http://localhost:5000
