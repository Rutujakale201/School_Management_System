import os
import cv2
import pickle
import face_recognition

from datetime import date

from models.student import Student
from models.attendance import Attendance


class FaceRecognition:

    # ==========================================
    # Project Paths
    # ==========================================

    BASE_DIR = os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )

    DATASET_PATH = os.path.join(
        BASE_DIR,
        "static",
        "face_data"
    )

    ENCODING_FOLDER = os.path.join(
        BASE_DIR,
        "encodings"
    )

    ENCODING_PATH = os.path.join(
        ENCODING_FOLDER,
        "encodings.pkl"
    )
        # ==========================================
    # Generate Face Encodings
    # ==========================================

    @staticmethod
    def generate_encodings():

        known_encodings = []
        known_names = []

        if not os.path.exists(
            FaceRecognition.DATASET_PATH
        ):

            print("Face Data Folder Not Found")
            return

        for filename in os.listdir(
            FaceRecognition.DATASET_PATH
        ):

            if not filename.lower().endswith(
                (".jpg", ".jpeg", ".png")
            ):
                continue

            image_path = os.path.join(
                FaceRecognition.DATASET_PATH,
                filename
            )

            image = cv2.imread(
                image_path
            )

            if image is None:
                continue

            rgb = cv2.cvtColor(
                image,
                cv2.COLOR_BGR2RGB
            )

            face_locations = face_recognition.face_locations(
                rgb
            )

            if len(face_locations) == 0:

                print(
                    "No Face Found :",
                    filename
                )

                continue

            encodings = face_recognition.face_encodings(
                rgb,
                face_locations
            )

            if len(encodings) == 0:
                continue

            known_encodings.append(
                encodings[0]
            )

            known_names.append(
                os.path.splitext(
                    filename
                )[0]
            )

            print(
                "Encoding Generated :",
                filename
            )

        os.makedirs(
            FaceRecognition.ENCODING_FOLDER,
            exist_ok=True
        )

        data = {

            "encodings": known_encodings,
            "names": known_names

        }

        with open(
            FaceRecognition.ENCODING_PATH,
            "wb"
        ) as file:

            pickle.dump(
                data,
                file
            )

        print("================================")
        print("Encoding File Created Successfully")
        print(FaceRecognition.ENCODING_PATH)
        print("================================")
    # ==========================================
    # Load Encodings
    # ==========================================

    @staticmethod
    def load_encodings():

        if not os.path.exists(
            FaceRecognition.ENCODING_PATH
        ):

            print("Encoding File Not Found")
            return None

        with open(
            FaceRecognition.ENCODING_PATH,
            "rb"
        ) as file:

            data = pickle.load(file)

        return data


    # ==========================================
    # Start Face Attendance
    # ==========================================

    @staticmethod
    def start_attendance():

        data = FaceRecognition.load_encodings()

        if data is None:

            print("Encoding File Not Found")
            return

        known_encodings = data["encodings"]
        known_names = data["names"]

        camera = cv2.VideoCapture(0)

        if not camera.isOpened():

            print("Cannot Open Camera")
            return

        print("================================")
        print("Face Attendance Started")
        print("================================")

        while True:

            success, frame = camera.read()

            if not success:
                break

            small_frame = cv2.resize(
                frame,
                (0, 0),
                fx=0.25,
                fy=0.25
            )

            rgb_small = cv2.cvtColor(
                small_frame,
                cv2.COLOR_BGR2RGB
            )

            face_locations = face_recognition.face_locations(
                rgb_small
            )

            face_encodings = face_recognition.face_encodings(
                rgb_small,
                face_locations
            ) 
            for face_encoding, face_location in zip(
                face_encodings,
                face_locations
            ):

                top, right, bottom, left = face_location

                matches = face_recognition.compare_faces(
                    known_encodings,
                    face_encoding,
                    tolerance=0.45
                )

                face_distances = face_recognition.face_distance(
                    known_encodings,
                    face_encoding
                )

                name = "Unknown"

                if len(face_distances) > 0:

                    best_match = face_distances.argmin()

                    if matches[best_match]:

                        name = known_names[best_match]

                        photo_name = name + ".jpeg"

                        student = Student.get_student_by_photo(
                            photo_name
                        )

                        if student:

                            student_id = student[0]

                            today = date.today()

                            already = Attendance.check_attendance(
                                student_id,
                                today
                            )

                            if not already:

                                Attendance.add_attendance(
                                    student_id,
                                    today,
                                    "Present",
                                    "Face Recognition"
                                )

                                print(
                                    f"{name} Attendance Saved"
                                )

                top *= 4
                right *= 4
                bottom *= 4
                left *= 4

                color = (0, 255, 0)

                if name == "Unknown":
                    color = (0, 0, 255)

                cv2.rectangle(
                    frame,
                    (left, top),
                    (right, bottom),
                    color,
                    2
                )

                cv2.rectangle(
                    frame,
                    (left, bottom - 35),
                    (right, bottom),
                    color,
                    cv2.FILLED
                )

                cv2.putText(
                    frame,
                    name,
                    (left + 8, bottom - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255, 255, 255),
                    2
                )
            cv2.imshow(
                "Face Attendance",
                frame
            )

            key = cv2.waitKey(1)

            if key == ord("q") or key == ord("Q"):
                break

        camera.release()

        cv2.destroyAllWindows()
            # ==========================================
    # Generate Frames For Website Camera
    # ==========================================

    @staticmethod
    def generate_frames():

        data = FaceRecognition.load_encodings()

        if data is None:
            return

        known_encodings = data["encodings"]
        known_names = data["names"]

        camera = cv2.VideoCapture(0)

        if not camera.isOpened():

            print("Cannot Open Camera")
            return

        marked_students = set()

        while True:

            success, frame = camera.read()

            if not success:
                break

            small_frame = cv2.resize(
                frame,
                (0, 0),
                fx=0.25,
                fy=0.25
            )

            rgb_small = cv2.cvtColor(
                small_frame,
                cv2.COLOR_BGR2RGB
            )

            face_locations = face_recognition.face_locations(
                rgb_small
            )

            face_encodings = face_recognition.face_encodings(
                rgb_small,
                face_locations
            )
            for face_encoding, face_location in zip(
                face_encodings,
                face_locations
            ):

                top, right, bottom, left = face_location

                matches = face_recognition.compare_faces(
                    known_encodings,
                    face_encoding,
                    tolerance=0.45
                )

                face_distances = face_recognition.face_distance(
                    known_encodings,
                    face_encoding
                )

                name = "Unknown"

                if len(face_distances) > 0:

                    best_match = face_distances.argmin()

                    if matches[best_match]:

                        name = known_names[best_match]

                        if name not in marked_students:

                            photo_name = name + ".jpeg"

                            student = Student.get_student_by_photo(
                                photo_name
                            )

                            if student:

                                student_id = student[0]

                                today = date.today()

                                already = Attendance.check_attendance(
                                    student_id,
                                    today
                                )

                                if not already:

                                    Attendance.add_attendance(
                                        student_id,
                                        today,
                                        "Present",
                                        "Face Recognition"
                                    )

                                    print(
                                        f"{name} Attendance Saved"
                                    )

                            marked_students.add(
                                name
                            )

                top *= 4
                right *= 4
                bottom *= 4
                left *= 4

                color = (
                    0,
                    255,
                    0
                )

                if name == "Unknown":

                    color = (
                        0,
                        0,
                        255
                    )

                cv2.rectangle(
                    frame,
                    (left, top),
                    (right, bottom),
                    color,
                    2
                )

                cv2.rectangle(
                    frame,
                    (left, bottom - 35),
                    (right, bottom),
                    color,
                    cv2.FILLED
                )

                cv2.putText(
                    frame,
                    name,
                    (left + 8, bottom - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255, 255, 255),
                    2
                )
                ret, buffer = cv2.imencode(
                ".jpg",
                frame
            )

            if not ret:
                continue

            frame_bytes = buffer.tobytes()

            yield (
                b'--frame\r\n'
                b'Content-Type: image/jpeg\r\n\r\n' +
                frame_bytes +
                b'\r\n'
            )

        camera.release()

            


            