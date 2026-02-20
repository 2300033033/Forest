# # from PIL import Image, ImageDraw
# # import numpy as np

# # def compress_image(image, target_size=(224, 224)):
# #     if image.mode != 'RGB':
# #         image = image.convert('RGB')

# #     resized = image.resize(target_size, Image.Resampling.LANCZOS)
# #     return resized

# # def create_patch_visualization(image, patch_size=16):
# #     width, height = image.size

# #     viz_image = image.copy()
# #     draw = ImageDraw.Draw(viz_image)

# #     for i in range(0, width, patch_size):
# #         draw.line([(i, 0), (i, height)], fill=(255, 255, 255), width=2)

# #     for j in range(0, height, patch_size):
# #         draw.line([(0, j), (width, j)], fill=(255, 255, 255), width=2)

# #     return viz_image

# # def image_to_patches(image, patch_size=16):
# #     img_array = np.array(image)
# #     height, width, channels = img_array.shape

# #     n_patches_h = height // patch_size
# #     n_patches_w = width // patch_size

# #     patches = []
# #     for i in range(n_patches_h):
# #         for j in range(n_patches_w):
# #             patch = img_array[
# #                 i*patch_size:(i+1)*patch_size,
# #                 j*patch_size:(j+1)*patch_size,
# #                 :
# #             ]
# #             patches.append(patch)

# #     return np.array(patches)












# from PIL import Image, ImageDraw
# import numpy as np

# def compress_image(image, target_size=(224, 224)):
#     if image.mode != 'RGB':
#         image = image.convert('RGB')
#     return image.resize(target_size, Image.Resampling.LANCZOS)

# def create_patch_visualization(image, patch_size=16):
#     viz_image = image.copy()
#     draw = ImageDraw.Draw(viz_image)
#     w, h = image.size

#     for i in range(0, w, patch_size):
#         draw.line([(i, 0), (i, h)], fill=(255, 255, 255), width=2)
#     for j in range(0, h, patch_size):
#         draw.line([(0, j), (w, j)], fill=(255, 255, 255), width=2)

#     return viz_image















from PIL import Image, ImageDraw

def compress_image(image, target=(224, 224)):
    return image.convert("RGB").resize(target)

def create_patch_visualization(image, patch=16):
    img = image.copy()
    draw = ImageDraw.Draw(img)
    w, h = img.size

    for i in range(0, w, patch):
        draw.line((i, 0, i, h), fill="white")
    for j in range(0, h, patch):
        draw.line((0, j, w, j), fill="white")

    return img
