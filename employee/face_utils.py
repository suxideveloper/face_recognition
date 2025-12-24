import cv2
import numpy as np


try:
    import face_recognition
    FACE_RECOGNITION_AVAILABLE = True
except ImportError:
    FACE_RECOGNITION_AVAILABLE = False
    print('face_recognition not installed in your machine')


import base64
import os
import json
from django.conf import settings


FACE_RECOGNITION_TOLERANCE =  getattr(settings, 'FACE_RECOGNITION_TOLERANCE ', 0.6)


def detect_faces_in_images(image):
    if not FACE_RECOGNITION_AVAILABLE:
        print('Face_recognition not availabe')
        return []
    if len(image.shape) == 3 and image.shape[2] == 3:
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    else:
        rgb_image = image
    face_locations = face_recognition.face_locations(rgb_image, model='hog')

    return face_locations


def get_face_encoding(image, face_location=None):
    if len(image.shape) == 3 and image.shape[2] == 3:
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    else:
        rgb_image = image

    if face_location is None:
        face_locations = face_recognition.face_locations(rgb_image, model='hog')
        if len(face_locations) == 0:
            print(' No face detected in image ')
            return None
        face_locations = [face_locations[0]]
    else:
        face_locations = [face_location]
    
    encodings = face_recognition.face_encodings(rgb_image, face_locations)

    if len(encodings) == 0:
        print(' could not generate face encoding')
        return None
    
    return encodings[0]

def compare_faces(known_encoding, unknown_encoding, tolerance=None):
    if tolerance is None:
        tolerance = FACE_RECOGNITION_TOLERANCE
    
    if known_encoding is None or unknown_encoding is None:
        return False, 1.0
    
    if isinstance(known_encoding, list):
        known_encoding = np.array(known_encoding)

    if isinstance(unknown_encoding, list):
        unknown_encoding =  np.array(unknown_encoding)
    
    distance = np.linalg.norm(known_encoding-unknown_encoding)
    is_match = distance <= tolerance
    return is_match, float(distance)
