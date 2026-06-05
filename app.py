import os
import tempfile

import streamlit as st

st.set_page_config(
    page_title="AI Drone Surveillance System",
    page_icon="🚁",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dark Light Theme
if "theme" not in st.session_state:
    st.session_state.theme = "Dark"

theme_toggle = st.sidebar.toggle(
    "🌙 Dark Mode",
    value=True
)

if theme_toggle:
    st.session_state.theme = "Dark"
else:
    st.session_state.theme = "Light"


# SIDEBAR


st.sidebar.title("🚁 AI Drone System")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Live Vision",
        "Voice Authentication",
        "Voice Control",
        "Autonomous Mode",
        "About Project"
    ]
)


# DASHBOARD


if menu == "Dashboard":

    st.title(
        "AI Powered Drone Surveillance & Monitoring System"
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        st.info(
            """
### Project Team

• Khusi

• Shashiwala Kumari

• Mithilesh Kumar

• Sushil Kumar
"""
        )

    with col2:

        st.success(
            """
### Academic Guidance

Mr. Aditya Gupta

NSTI Trainer
"""
        )

    st.markdown("---")

    st.subheader("System Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "Humans",
            "0"
        )

    with c2:
        st.metric(
            "Vehicles",
            "0"
        )

    with c3:
        st.metric(
            "Animals",
            "0"
        )

    with c4:
        st.metric(
            "System",
            "READY"
        )

    st.markdown("---")

    st.subheader("Mission Status")

    st.success(
        "Mission Control Ready"
    )

    st.info(
        "Awaiting Commands"
    )

    st.markdown("---")

    st.subheader("Available Modules")

    st.write("✓ Voice Authentication")
    st.write("✓ Voice Command Processing")
    st.write("✓ Human Detection")
    st.write("✓ Vehicle Detection")
    st.write("✓ Animal Detection")
    st.write("✓ Face Recognition")
    st.write("✓ Object Tracking")
    st.write("✓ Mission Manager")
    st.write("✓ Autonomous Drone Mode")

    st.markdown("---")

    st.subheader("System Architecture")

    st.code(
"""
Camera
   ↓
YOLO Detection
   ↓
Object Tracking
   ↓
Face Recognition
   ↓
Mission Manager
   ↓
Decision Engine
   ↓
Drone Executor
   ↓
Autonomous Action
"""
    )


# LIVE VISION


elif menu == "Live Vision":

    try:
        import cv2
        from core.vision_engine import VisionEngine
    except ImportError as exc:
        st.error("Live Vision is unavailable in this environment.")
        st.write(
            "OpenCV failed to import because the deployment environment is missing required libraries."
        )
        st.write(
            "Use `opencv-python-headless` for headless deployment or install the system package that provides `libGL.so.1`."
        )
        st.write(f"Error: {exc}")
        st.stop()

    st.title("Live Vision Module")

    st.markdown("---")

    if "camera_running" not in st.session_state:

        st.session_state.camera_running = False

    camera_available = False
    camera_error = None

    try:
        test_cap = cv2.VideoCapture(0)
        camera_available = test_cap.isOpened()
        test_cap.release()
    except Exception as exc:
        camera_available = False
        camera_error = exc

    if not camera_available:
        st.warning(
            "Live Vision is unavailable because no webcam is accessible in this environment."
        )
        st.info(
            "This feature requires a local camera device. Cloud deployments typically do not expose /dev/video0."
        )
        if camera_error is not None:
            st.write(f"Error details: {camera_error}")

        uploaded_video = st.file_uploader(
            "Upload a video file to test Live Vision in a cloud environment",
            type=["mp4", "mov", "avi", "mkv"]
        )

        if uploaded_video is not None:
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as temp_video:
                temp_video.write(uploaded_video.read())
                temp_path = temp_video.name

            vision = VisionEngine()
            cap = cv2.VideoCapture(temp_path)

            human_metric = st.empty()
            vehicle_metric = st.empty()
            animal_metric = st.empty()
            frame_placeholder = st.empty()

            while cap.isOpened():
                success, frame = cap.read()
                if not success:
                    break

                (
                    frame,
                    humans,
                    vehicles,
                    animals
                ) = vision.process_frame(frame)

                human_metric.metric("Humans", humans)
                vehicle_metric.metric("Vehicles", vehicles)
                animal_metric.metric("Animals", animals)

                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame_placeholder.image(
                    frame,
                    channels="RGB",
                    use_container_width=True
                )

            cap.release()
            os.remove(temp_path)

        st.info(
            "If you want full webcam Live Vision, run this app locally on a machine with a webcam."
        )
    else:
        col1, col2 = st.columns(2)

        with col1:

            if st.button("Start Camera"):

                st.session_state.camera_running = True

        with col2:

            if st.button("Stop Camera"):

                st.session_state.camera_running = False

        human_metric = st.empty()
        vehicle_metric = st.empty()
        animal_metric = st.empty()

        frame_placeholder = st.empty()

        if st.session_state.camera_running:

            vision = VisionEngine()

            cap = cv2.VideoCapture(0)

            while st.session_state.camera_running:

                success, frame = cap.read()

                if not success:
                    st.warning("Unable to read from the camera. Stopping Live Vision.")
                    break

                (
                    frame,
                    humans,
                    vehicles,
                    animals
                ) = vision.process_frame(frame)

                human_metric.metric(
                    "Humans",
                    humans
                )

                vehicle_metric.metric(
                    "Vehicles",
                    vehicles
                )

                animal_metric.metric(
                    "Animals",
                    animals
                )

                frame = cv2.cvtColor(
                    frame,
                    cv2.COLOR_BGR2RGB
                )

                frame_placeholder.image(
                    frame,
                    channels="RGB",
                    use_container_width=True
                )

            cap.release()

        # In Streamlit / headless deployments, OpenCV GUI window cleanup is unnecessary
        # and may fail when OpenCV is installed as opencv-python-headless.

# VOICE AUTHENTICATION


elif menu == "Voice Authentication":

    st.title(
        "Voice Authentication"
    )

    st.markdown("---")

    voice_path = st.text_input(
        "Enter Voice File Path"
    )

    if st.button(
        "Authenticate"
    ):

        try:

            from core.voice_auth import (
                VoiceAuthenticator
            )

            auth = VoiceAuthenticator()

            result = auth.authenticate(
                voice_path
            )

            if result:

                st.success(
                    "ACCESS GRANTED"
                )

            else:

                st.error(
                    "ACCESS DENIED"
                )

        except Exception as ex:

            st.error(
                str(ex)
            )


# VOICE CONTROL


elif menu == "Voice Control":

    st.title(
        "Voice Command Control"
    )

    st.markdown("---")

    command = st.text_input(
        "Enter Command"
    )

    if st.button(
        "Execute Command"
    ):

        try:

            from core.command_classifier import (
                CommandClassifier
            )

            from core.drone_command_executor import (
                DroneCommandExecutor
            )

            classifier = CommandClassifier()

            executor = DroneCommandExecutor()

            drone_command = classifier.classify(
                command
            )

            st.success(
                f"Detected Command : {drone_command}"
            )

            executor.execute(
                drone_command
            )

        except Exception as ex:

            st.error(
                str(ex)
            )


# AUTONOMOUS MODE


elif menu == "Autonomous Mode":

    st.title(
        "Autonomous Drone Mode"
    )

    st.markdown("---")

    st.success(
        "AI Mission Controller Ready"
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        if st.button(
            "Start Mission"
        ):

            st.success(
                "Mission Started"
            )

    with col2:

        if st.button(
            "Pause Mission"
        ):

            st.warning(
                "Mission Paused"
            )

    with col3:

        if st.button(
            "Emergency Stop"
        ):

            st.error(
                "Emergency Stop Activated"
            )

    st.markdown("---")

    st.subheader(
        "Mission Parameters"
    )

    st.write(
        "Target Detection : Enabled"
    )

    st.write(
        "Obstacle Avoidance : Enabled"
    )

    st.write(
        "Tracking : Enabled"
    )

    st.write(
        "Decision Engine : Enabled"
    )


# ABOUT PROJECT


elif menu == "About Project":

    st.title(
        "About Project"
    )

    st.markdown("---")

    st.write(
        """
AI Powered Drone Surveillance & Monitoring System
is an Artificial Intelligence based surveillance
platform developed for object detection,
tracking and autonomous drone decision making.

Features:

• Human Detection

• Vehicle Detection

• Animal Detection

• Face Recognition

• Object Tracking

• Voice Authentication

• Voice Command Processing

• Autonomous Decision Engine

• Mission Management

Current Version:

Software Simulation Platform

Future Enhancements:

• Pixhawk Integration

• MAVLink Communication

• GPS Navigation

• LiDAR Obstacle Avoidance

• Autonomous Flight
"""
    )

    st.markdown("---")

    st.info(
        """
Project Team

Khusi

Shashiwala Kumari

Mithilesh Kumar

Sushil Kumar
"""
    )

    st.success(
        """
Guided By

Mr. Aditya Gupta

NSTI Trainer
"""
    )


# FOOTER


st.markdown("---")

st.caption(
    "AI Powered Drone Surveillance & Monitoring System | AIPA Final Project"
)