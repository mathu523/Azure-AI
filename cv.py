from azure.cognitiveservices.vision.computervision import ComputerVisionClient
from msrest.authentication import CognitiveServicesCredentials

endpoint = ""
key = ""

client = ComputerVisionClient(endpoint, CognitiveServicesCredentials(key))

image_url = "https://raw.githubusercontent.com/Azure-Samples/cognitive-services-sample-data-files/master/ComputerVision/Images/dog.jpg"

result = client.analyze_image(
    image_url,
    visual_features=["Categories", "Objects", "Description"]
)

print("Image Description:")
for caption in result.description.captions:
    print("-", caption.text)

print("\nObjects Detected:")
for obj in result.objects:
    print("-", obj.object_property)
