import tkinter as tk
from tkinter import messagebox
import pyttsx3
import cv2
import mediapipe as mp

class ExpertSystemGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🧠 Advanced Expert System - Computer Diagnosis")
        self.root.geometry("600x500")
        self.root.config(bg="#f0f4f7")

        # Text to speech setup
        self.engine = pyttsx3.init()  # Initialize TTS engine
        voices = self.engine.getProperty('voices')  # Get all voices
        for v in voices:
            if "English" in v.name:  # Use an English voice
                self.engine.setProperty('voice', v.id)

        # Questions
        self.questions = [
            "Does the computer turn on?",
            "Is there any error message?",
            "Is the computer running very slowly?",
            "Is the system overheating?",
            "Is the internet not working?",
            "Is there unusual noise from the CPU?",
        ]

        # Rules for diagnosis
        self.rules = {
            "power_issue": ["no", None, None, None, None, None],
            "software_error": ["yes", "yes", None, None, None, None],
            "performance_issue": ["yes", None, "yes", None, None, None],
            "overheating_issue": ["yes", None, None, "yes", None, None],
            "network_issue": ["yes", None, None, None, "yes", None],
            "hardware_issue": ["yes", None, None, None, None, "yes"],
        }

        # Output messages
        self.diagnoses = {
            "power_issue": "⚡ Power Issue: Check power cable or adapter.",
            "software_error": "💻 Software Issue: Try restarting or reinstalling system.",
            "performance_issue": "🐢 System is slow: Close apps or upgrade RAM.",
            "overheating_issue": "🔥 Overheating detected: Clean fan & improve ventilation.",
            "network_issue": "🌐 Network Issue: Check Wi-Fi router.",
            "hardware_issue": "🔧 Hardware Issue: Possible fan or hard disk problem.",
        }

        self.answers = {}  # Store user responses
        self.current_question = 0  # Track current question

        # Title Label
        tk.Label(root, text="Computer Diagnosis System",
                 font=("Arial", 18, "bold"), bg="#f0f4f7", fg="#003366").pack(pady=20)

        # Question Label
        self.label = tk.Label(root, text=self.questions[self.current_question],
                              font=("Arial", 14), wraplength=500, bg="#f0f4f7", fg="#000")
        self.label.pack(pady=30)

        # Speak first question
        self.speak(self.questions[self.current_question])

        # Buttons frame
        self.button_frame = tk.Frame(root, bg="#f0f4f7")
        self.button_frame.pack()

        # YES Button
        self.yes_button = tk.Button(self.button_frame, text="YES",
                                    command=lambda: self.next_question("yes"),
                                    width=10, height=2, bg="#4CAF50", fg="white", font=("Arial", 12, "bold"))
        self.yes_button.grid(row=0, column=0, padx=20)

        # NO Button
        self.no_button = tk.Button(self.button_frame, text="NO",
                                   command=lambda: self.next_question("no"),
                                   width=10, height=2, bg="#f44336", fg="white", font=("Arial", 12, "bold"))
        self.no_button.grid(row=0, column=1, padx=20)

        # Face Input Button ✅
        self.face_button = tk.Button(self.button_frame, text="👀 Face Input",
                                     command=self.face_input,
                                     width=12, height=2, bg="#009688", fg="white", font=("Arial", 12, "bold"))
        self.face_button.grid(row=1, column=0, columnspan=2, pady=20)

        # Result label
        self.result_label = tk.Label(root, text="", font=("Arial", 13),
                                     bg="#f0f4f7", fg="#003366", wraplength=500)
        self.result_label.pack(pady=30)

        # Restart button
        self.restart_button = tk.Button(root, text="Restart", command=self.restart,
                                        width=12, height=2, bg="#2196F3", fg="white", font=("Arial", 11, "bold"))
        self.restart_button.pack(pady=10)
        self.restart_button.config(state="disabled")

    # Speech Output
    def speak(self, text):
        self.engine.say(text)  # Convert text to speech
        self.engine.runAndWait()

    # Face Direction YES/NO Control
    def face_input(self):
        mp_face_mesh = mp.solutions.face_mesh  # Initialize face mesh
        face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)  # Get facial landmarks
        cap = cv2.VideoCapture(0)  # Open webcam

        self.label.config(text="👀 Look LEFT for YES, RIGHT for NO")
        self.root.update()

        while True:
            ret, frame = cap.read()  # Capture video frame
            if not ret:
                break

            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            result = face_mesh.process(frame_rgb)

            if result.multi_face_landmarks:
                h, w, _ = frame.shape
                landmarks = result.multi_face_landmarks[0].landmark
                nose_x = landmarks[1].x * w  # Nose tip position
                center_x = w / 2

                # Look left = YES
                if nose_x < center_x - 40:
                    cap.release()
                    cv2.destroyAllWindows()
                    self.next_question("yes")
                    return

                # Look right = NO
                elif nose_x > center_x + 40:
                    cap.release()
                    cv2.destroyAllWindows()
                    self.next_question("no")
                    return

            cv2.imshow("Face Input (Press Q to Cancel)", frame)

            # Exit face input
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()

    # Next question logic
    def next_question(self, answer):
        self.answers[self.questions[self.current_question]] = answer
        self.current_question += 1

        # If more questions remain
        if self.current_question < len(self.questions):
            next_q = self.questions[self.current_question]
            self.label.config(text=next_q)
            self.speak(next_q)
        else:
            self.diagnose()

    # Diagnosis logic
    def diagnose(self):
        matched_issue = None
        for issue, pattern in self.rules.items():
            match = True
            for i, expected in enumerate(pattern):
                if expected is not None and expected != self.answers[self.questions[i]]:
                    match = False
                    break
            if match:
                matched_issue = issue
                break

        diagnosis = self.diagnoses.get(matched_issue, "✅ Your computer seems fine.")
        self.label.config(text="Diagnosis Complete ✅")
        self.result_label.config(text=diagnosis)
        self.speak(diagnosis)

        # Disable buttons after completion
        self.yes_button.config(state="disabled")
        self.no_button.config(state="disabled")
        self.face_button.config(state="disabled")
        self.restart_button.config(state="normal")

    # Restart system
    def restart(self):
        self.answers.clear()
        self.current_question = 0
        self.label.config(text=self.questions[self.current_question])
        self.result_label.config(text="")
        self.yes_button.config(state="normal")
        self.no_button.config(state="normal")
        self.face_button.config(state="normal")
        self.restart_button.config(state="disabled")
        self.speak(self.questions[self.current_question])

if __name__ == "__main__":
    root = tk.Tk()
    app = ExpertSystemGUI(root)
    root.mainloop()
