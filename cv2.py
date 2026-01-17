from azure.cognitiveservices.vision.face import FaceClient
from msrest.authentication import CognitiveServicesCredentials
from azure.cognitiveservices.vision.face.models import FaceAttributeType

endpoint = ""
key = ""

face_client = FaceClient(
    endpoint,
    CognitiveServicesCredentials(key)
)

image_url = (
    "https://raw.githubusercontent.com/"
    "Azure-Samples/cognitive-services-sample-data-files/"
    "master/Face/images/detection1.jpg"
)

faces = face_client.face.detect_with_url(
    image_url,
    return_face_attributes=[
        FaceAttributeType.age,
        FaceAttributeType.emotion,
        FaceAttributeType.smile
    ]
)

print("Faces detected:", len(faces))

for i, face in enumerate(faces, start=1):
    print(f"\nFace {i}")
    print("Age:", face.face_attributes.age)
    print("Smile:", face.face_attributes.smile)
    print("Emotion:", face.face_attributes.emotion)
