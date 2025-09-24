# 🚦 Live Security & Compliance Dashboard 🚦

A real-time monitoring tool using AI to analyze video feeds for security, compliance, and facial attributes.


<img width="1440" height="900" alt="Screenshot 2025-09-24 at 7 35 21 PM" src="https://github.com/user-attachments/assets/c38b10a2-ace2-44f4-8683-88bdfe957bb4" />


## Features
* Real-time Person Detection & Counting: Utilizes OpenCV's Haar Cascade classifier to detect and count the number of people in the frame.

* Emotion & Gender Analysis: Leverages the DeepFace library to accurately predict the dominant emotion (e.g., happy, sad, neutral) and gender of each detected person.

Automated Compliance Checks:

* Overcrowding Alert: Automatically flags a "Non-Compliant" status if the number of people exceeds a predefined limit (currently set to 1).

* Dress Code Verification: Simulates a uniform check by analyzing the color of the upper body region. It checks for a specific color (blue) to determine compliance.

* Dynamic Visual Overlay: All information, including bounding boxes, compliance statuses, and analytical results, is displayed directly on the live video feed for immediate insights.

## Technologies Used
**Python 3**

**OpenCV**: For video capture, face detection, and image processing.

**DeepFace**: For high-accuracy emotion and gender recognition.

**NumPy**: For numerical operations and image manipulation.



## Setup and Installation
Follow these steps to get the project running on your local machine.

### Prerequisites

Python 3.7 or higher

pip (Python package installer)

A webcam connected to your computer

### Step-by-Step Guide

Clone the Repository
Open your terminal and clone this project repository.

```Bash
git clone https://github.com/yadavankush2404/live_security_dashboard.git
cd live_security_dashboard
```
Create a Virtual Environment
It's highly recommended to use a virtual environment to manage project dependencies.

Windows:

```Bash
python -m venv venv
venv\Scripts\activate
```
macOS / Linux:

```Bash
python3 -m venv venv
source venv/bin/activate
```

Install Dependencies
Now, install these packages using pip:

```Bash
pip install -r requirements.txt
```
Note: The first time DeepFace runs, it will automatically download pre-trained model weights, which may take a few minutes.

Place the Haar Cascade Model
The script requires the `haarcascade_frontalface_default.xml` file for face detection. If you don't have it, create a models folder in the root directory and download the file into it from the OpenCV GitHub repository. 

The script in this repository already expects this file path: `models/haarcascade_frontalface_default.xml`

## How to Run
With your virtual environment activated and dependencies installed, run the main script from the terminal:

```Bash
python app.py
```
A window showing your webcam feed will appear. To stop the application, make sure the window is active (click on it) and press the 'q' key.

## How It Works
The application follows a continuous loop to process the video feed frame-by-frame:

Capture Frame: A single frame is captured from the webcam.

Face Detection: The frame is converted to grayscale and passed to the Haar Cascade classifier, which returns the coordinates of all detected faces.

Iterate and Analyze: The script loops through each detected face.

An ROI (Region of Interest) is cropped for the face and the upper body.

The face ROI is sent to DeepFace for emotion and gender analysis. The align=True parameter is used to standardize the face, significantly improving model accuracy.

The upper body ROI is converted to the HSV color space to perform a color mask check for dress code compliance.

Visualize Results: All collected data (bounding boxes, text annotations for compliance, emotion, and gender) is drawn onto the original color frame.

Display: The final, annotated frame is displayed on the screen.

`[Capture Frame]` ➡️ `[Detect Faces]` ➡️ `[Analyze Each Face]` ➡️ `[Draw Overlays]` ➡️ `[Display Frame]`

## License
This project is licensed under the MIT License. See the LICENSE file for more details.
