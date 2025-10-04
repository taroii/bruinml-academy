# BruinML Academy 

### Getting Started

1. Install manim

https://3b1b.github.io/manim/getting_started/installation.html

2. Install dependencies (in a virtual env)

```{bash}
pip install -r requirements.txt
```

3. To render and view the full animation, run:

```{bash}
manim -pql testing.py BanditIntroSlower
```

- ```-p``` previews the video after rendering
- ```-ql``` uses low quality for faster rendering (```-qh``` or ```-qk``` for high or 4k quality)
- ```BanditIntroSlower``` is the scene class name
- Rendered media will be stored in ./media 

4. To render smaller parts of the scene, you have a few options.

   1. Render test scene only:
    ```{bash} 
    manim -pql testing.py TestSection
    ```
    - Renders animation defined in the TestSection class definition.

    2. Render specific time range:
    ```{bash}
    manim -pql -n 0,100 testing.py BanditIntroSlower
    ```
     - The ```-n 0,100``` renders frames 0-100 from the whole animation.

    3. Render just the last frame as an image:
   ```{bash}
   manim -pql -s testing.py BanditIntroSlower
   ```
    - The ```-s``` flag saves the last frame as a PNG instead of rendering the video.