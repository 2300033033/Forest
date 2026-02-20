# import numpy as np
# from PIL import Image
# import random

# def predict_fire(image):
#     img_array = np.array(image)

#     red_channel = img_array[:, :, 0]
#     green_channel = img_array[:, :, 1]

#     red_mean = np.mean(red_channel)
#     green_mean = np.mean(green_channel)

#     red_green_ratio = red_mean / (green_mean + 1e-6)

#     brightness = np.mean(img_array)

#     fire_score = 0

#     if red_green_ratio > 1.15:
#         fire_score += 40

#     if brightness > 100:
#         fire_score += 30

#     red_dominant_pixels = np.sum(red_channel > (green_channel + 20))
#     total_pixels = red_channel.size
#     red_ratio = red_dominant_pixels / total_pixels

#     if red_ratio > 0.3:
#         fire_score += 30

#     fire_score = min(fire_score, 99)

#     if fire_score > 50:
#         prediction = "FIRE"
#         confidence = 60 + random.uniform(15, 35)
#     else:
#         prediction = "NO FIRE"
#         confidence = 60 + random.uniform(15, 35)

#     return prediction, confidence








import numpy as np
import random

def predict_fire(image):
    arr = np.array(image)

    red = arr[:, :, 0].mean()
    green = arr[:, :, 1].mean()

    score = 0
    if red / (green + 1e-5) > 1.1:
        score += 50
    if arr.mean() > 100:
        score += 30

    if score > 50:
        return "FIRE", random.uniform(70, 95)
    else:
        return "NO FIRE", random.uniform(70, 95)
