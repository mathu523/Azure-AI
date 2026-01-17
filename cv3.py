from azure.cognitiveservices.vision.computervision import ComputerVisionClient
from msrest.authentication import CognitiveServicesCredentials

# Azure AI Vision credentials
endpoint = ""
key = ""

client = ComputerVisionClient(
    endpoint,
    CognitiveServicesCredentials(key)
)

# Public image URL
image_url = "https://raw.githubusercontent.com/Azure-Samples/cognitive-services-sample-data-files/master/ComputerVision/Images/faces.jpg"

# Analyze image
result = client.analyze_image(
    image_url,
    visual_features=["Description", "Objects"]
)

# Image description
print("Image Description:")
for caption in result.description.captions:
    print("-", caption.text)

# People detection
print("\nPeople Detected:")
for obj in result.objects:
    if obj.object_property == "person":
        print("- Person detected")
