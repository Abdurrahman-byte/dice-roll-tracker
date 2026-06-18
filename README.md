# 🎲 Dice Roll Tracker (Python CLI App)

A simple command-line Python application that simulates dice rolling and tracks the total number of rolls using JSON file storage.



📌 Overview

This project is a beginner-friendly dice rolling simulator that allows users to roll a virtual dice and keep track of how many times they have rolled it.

It also includes persistent storage using a JSON file so that roll data is saved and loaded between sessions.



✨ Features

* 🎲 Roll a virtual dice (1–6)
* 📊 Track total number of rolls
* 💾 Save roll data to a JSON file
* 📂 Load previous roll data
* 🔄 Persistent state between program runs
* 🚪 Exit with summary of total rolls



🛠️ Technologies Used

* Python 3
* Random module
* JSON file handling
* File I/O operations
* Loops and conditional statements



🚀 How to Run

1. Clone the repository

```bash id="r1q9ld"
git clone https://github.com/Abdurrahman-byte/dice-roll-tracker.git
```

2. Navigate into the project folder

```bash id="t9k2sd"
cd dice-roll-tracker
```

3. Run the program

```bash id="p4x8lm"
python main.py
```



🎮 How It Works

When the program starts, you will see a menu:

```text id="k8q1aa"
--- Roll Dice ---
1. Roll Dice
2. Load Data
3. Save Data
4. Quit
```

Options:

* **1** → Roll the dice (random number from 1 to 6)
* **2** → Load previously saved roll count
* **3** → Save current roll count
* **4** → Exit program and show total rolls

---

📂 Project Structure

```text id="z2m8qp"
dice-roll-tracker/
│
├── main.py
├── dice.json
└── README.md
```



🧠 Concepts Practiced

This project helped reinforce:

* Random number generation
* State tracking using variables
* File handling with JSON
* Persistent storage concepts
* Menu-driven program design
* Loop control and user input handling


🔮 Future Improvements

* 🎲 Add multiple dice support (2D6, 3D6, etc.)
* 📊 Track roll history (not just count)
* 👤 Add player profiles
* 📈 Show statistics (average, most rolled number)
* 🎮 Convert into a GUI game (Tkinter or web version)
* 🏆 Add achievements (e.g., “rolled 100 times”)



⚠️ Known Limitations

* Only tracks total roll count, not individual results
* No error handling for corrupted JSON file
* Single global session (no multiple users)



👨‍💻 Author

Abdurrahman
Python Developer | AI/ML Enthusiast



⭐ Project Goal

This project was built to practice Python randomness, file handling, and persistent data storage while creating a simple interactive CLI game.
