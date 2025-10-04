# BruinML Academy 

### Getting Started

1. Install manim

https://3b1b.github.io/manim/getting_started/installation.html

2. Install dependencies (in a virtual env)

```{bash}
pip install -r requirements.txt
```

3. To render and view animations, run:

```{bash}
manim -pql testing.py BanditIntroSlower
```

- ```-p``` previews the video after rendering
- ```-ql``` uses low quality for faster rendering (```-qh``` or ```-qk``` for high or 4k quality)
- ```BanditIntroSlower``` is the scene class name
- 
