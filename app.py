
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Python Clock</title>

        <style>
            * {
                box-sizing: border-box;
            }

            body {
                background: #101827;
                color: white;
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                margin: 0;
            }

            .container {
                background: #1e293b;
                padding: 40px;
                border-radius: 15px;
                text-align: center;
                width: 90%;
                max-width: 450px;
            }

            h1 {
                color: #f8fafc;
            }

            #clock {
                font-size: 55px;
                font-weight: bold;
                color: #38bdf8;
                margin: 30px 0;
            }

            #date {
                color: #cbd5e1;
                margin-bottom: 25px;
            }

            button {
                padding: 12px 18px;
                margin: 5px;
                border: none;
                border-radius: 6px;
                background: #0284c7;
                color: white;
                cursor: pointer;
            }

            button:hover {
                background: #0369a1;
            }

            input {
                width: 80px;
                padding: 10px;
                margin: 10px 3px;
                border-radius: 5px;
                border: none;
            }

            .section {
                margin-top: 25px;
            }
        </style>
    </head>

    <body>

        <div class="container">

            <h1>My Clock App</h1>

            <div id="clock">00:00:00</div>
            <p id="date"></p>

            <div>
                <button onclick="showSection('clock')">Clock</button>
                <button onclick="showSection('stopwatch')">Stopwatch</button>
                <button onclick="showSection('timer')">Timer</button>
            </div>

            <div id="stopwatch" class="section" hidden>
                <h2 id="stopwatchDisplay">00:00:00</h2>
                <button onclick="startStopwatch()">Start</button>
                <button onclick="pauseStopwatch()">Pause</button>
                <button onclick="resetStopwatch()">Reset</button>
            </div>

            <div id="timer" class="section" hidden>
                <h2 id="timerDisplay">00:00</h2>

                <input type="number" id="minutes" placeholder="Minutes" min="0">
                <input type="number" id="seconds" placeholder="Seconds" min="0" max="59">

                <br>

                <button onclick="startTimer()">Start</button>
                <button onclick="pauseTimer()">Pause</button>
                <button onclick="resetTimer()">Reset</button>
            </div>

        </div>

        <script>
            // DIGITAL CLOCK
            function updateClock() {
                const now = new Date();

                document.getElementById("clock").textContent =
                    now.toLocaleTimeString("en-GB");

                document.getElementById("date").textContent =
                    now.toDateString();
            }

            setInterval(updateClock, 1000);
            updateClock();

            // NAVIGATION
            function showSection(section) {
                document.getElementById("clock").hidden = section !== "clock";
                document.getElementById("date").hidden = section !== "clock";
                document.getElementById("stopwatch").hidden = section !== "stopwatch";
                document.getElementById("timer").hidden = section !== "timer";
            }

            // STOPWATCH
            let stopwatchTime = 0;
            let stopwatchInterval = null;

            function startStopwatch() {
                if (stopwatchInterval) return;

                stopwatchInterval = setInterval(() => {
                    stopwatchTime++;

                    let h = Math.floor(stopwatchTime / 3600);
                    let m = Math.floor((stopwatchTime % 3600) / 60);
                    let s = stopwatchTime % 60;

                    document.getElementById("stopwatchDisplay").textContent =
                        `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
                }, 1000);
            }

            function pauseStopwatch() {
                clearInterval(stopwatchInterval);
                stopwatchInterval = null;
            }

            function resetStopwatch() {
                pauseStopwatch();
                stopwatchTime = 0;
                document.getElementById("stopwatchDisplay").textContent = "00:00:00";
            }

            // TIMER
            let timerTime = 0;
            let timerInterval = null;

            function startTimer() {
                if (timerInterval) return;

                if (timerTime === 0) {
                    const m = Number(document.getElementById("minutes").value);
                    const s = Number(document.getElementById("seconds").value);

                    if (!Number.isInteger(m) || !Number.isInteger(s) ||
                        m < 0 || s < 0 || s > 59 || m + s === 0) {
                        alert("Enter a valid duration.");
                        return;
                    }

                    timerTime = m * 60 + s;
                }

                timerInterval = setInterval(() => {
                    timerTime--;

                    let m = Math.floor(timerTime / 60);
                    let s = timerTime % 60;

                    document.getElementById("timerDisplay").textContent =
                        `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;

                    if (timerTime <= 0) {
                        pauseTimer();
                        alert("Time is up!");
                    }
                }, 1000);
            }

            function pauseTimer() {
                clearInterval(timerInterval);
                timerInterval = null;
            }

            function resetTimer() {
                pauseTimer();
                timerTime = 0;
                document.getElementById("timerDisplay").textContent = "00:00";
                document.getElementById("minutes").value = "";
                document.getElementById("seconds").value = "";
            }
        </script>

    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
