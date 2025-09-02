# Python Habit Tracker

A minimalist yet powerful desktop application for creating, tracking, and managing daily habits. This project is built entirely with Python and its standard Tkinter library, providing a clean and intuitive graphical user interface to help users build and maintain positive streaks.

-----


## About The Project

The Python Habit Tracker was developed as a practice project to master core object-oriented programming (OOP) principles and GUI development with Tkinter. The application follows a clean architecture, separating the core logic (the "brain") from the user interface (the "face"), which makes it easy to maintain and extend. It serves as a practical tool for anyone looking to build consistency in their daily routines.

-----

## Key Features

  * **Create Habits:** Add new habits with a descriptive title to your personal tracker.
  * **Track Streaks:** Mark habits as "done" for the day to visually see your streak counter increment.
  * **Dynamic Display:** The list of habits updates in real-time after every action, providing immediate feedback.
  * **Search Functionality:** Quickly find a specific habit by typing a keyword. The list will filter to show only relevant results.
  * **Intuitive Layout:** A two-panel layout separates user controls (adding, marking, searching) from the main display list for a clean user experience.

-----

## Technology Stack

This project relies on Python's robust standard library, requiring no external packages.

  * **Python 3**
  * **Tkinter** (for the Graphical User Interface)

-----

## Project Structure

The codebase is organized into two main files to ensure a clear separation of concerns:

```
/
├── logic.py        # Contains the backend logic, including the Habit and HabitTracker classes.
└── gui.py          # Contains the frontend GUI code, built with Tkinter.
```

  * `logic.py`: The "brain" of the application. It handles all data management, such as creating, updating, and finding habits. It has no knowledge of the graphical interface.
  * `gui.py`: The "face" of the application. It handles drawing all widgets (buttons, listbox, etc.) and connecting user actions to the backend logic in `logic.py`.

-----

## Getting Started

Follow these steps to get a local copy up and running.

### Prerequisites

Ensure you have **Python 3** installed on your system. Tkinter is included with most standard Python installations. You can check your Python version by running:

```sh
python --version
```

### Installation

1.  **Clone the repository:**
    ```sh
    git clone https://github.com/your-username/python-habit-tracker.git
    ```
2.  **Navigate to the project directory:**
    ```sh
    cd python-habit-tracker
    ```
3.  **Run the application:**
    The `gui.py` file is the entry point for the application.
    ```sh
    python gui.py
    ```

-----

## How to Use

1.  **Add a Habit:** Type the title of your new habit in the "habit title" input box and click the "Add habit" button.
2.  **Mark a Habit as Done:** See the list of habits on the right. Enter the number of the habit you completed into the "habit index" box and click the "Done habit" button.
3.  **Search for a Habit:** Type a keyword into the "Keyword" input box and click "Search habit" to filter the list.
4.  **View All Habits:** To see the full list again after a search, simply click the "Display all habit" button.

-----

## Future Roadmap

  * [ ] **Data Persistence:** Save the habit list to a local file (JSON/CSV) to preserve data between sessions.
  * [ ] **Delete Habit:** Add a "Delete" button to remove habits.
  * [ ] **Edit Habit:** Allow users to edit the title of an existing habit.
  * [ ] **Advanced Statistics:** Track metrics like overall completion rate and longest streak.

See the [open issues](https://www.google.com/search?q=https://github.com/your-username/python-habit-tracker/issues) for a full list of proposed features (and known issues).

-----

## Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

If you have a suggestion that would make this better, please fork the repo and create a pull request. You can also simply open an issue with the tag "enhancement".

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

-----

## License

Distributed under the MIT License. See `LICENSE` for more information.