Bangladesh Clock (Tkinter)
==========================

A simple digital clock made with Python Tkinter that shows the current time in Bangladesh Standard Time (GMT+06:00) along with the day and date.

Features
--------
- Displays current time in 12-hour format (with AM/PM).
- Shows day name (e.g., Monday, Tuesday).
- Shows current date in DD-MM-YYYY format.
- Updates automatically every second.
- Built with Tkinter (no heavy dependencies).

Project Structure
-----------------
BangladeshClock/
│
├── clock.py       # Main clock application
└── README.txt     # Project documentation

Installation & Usage
--------------------
1. Clone or download this repo
   git clone https://github.com/your-username/BangladeshClock.git
   cd BangladeshClock

2. Install dependencies
   This project requires pytz (for timezone handling).
   pip install pytz

   If you want to rely only on your system’s timezone, you can remove pytz and just use datetime.now().

3. Run the clock
   python clock.py

Preview
-------
When running, the app will show something like:

Friday
07:45:12 PM
21-08-2025

Built With
----------
- Python 3.x
- Tkinter – GUI library
- pytz – Timezone support

Contributing
------------
Feel free to fork this project and add features such as:
- Customizable themes (dark/light mode).
- Alarm functionality.
- Different timezone support.

License
-------
This project is open-source and free to use.
