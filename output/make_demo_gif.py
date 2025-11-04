import imageio.v2 as imageio
from PIL import Image
img1 = imageio.imread('assets/classification_report.png')
img2 = imageio.imread('output/demo_plot.png')
imageio.mimsave('assets/demo.gif', [img1, img2], fps=1)
print("Saved assets/demo.gif")
