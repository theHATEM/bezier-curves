# Bezier Curve Visualizer

An interactive **Bezier Curve Visualizer** built with Python & Pygame.  
It lets you place control points, visualize recursive linear interpolation, and animate smooth Bezier curves.

---

## 📂 Project Structure

- **main.py** – Runs the Pygame loop, handles input (mouse & keyboard), and animates the Bezier curve.  
- **point.py** – Defines the `Point` class (coordinates + helpers like `get_pos()`, `get_x()`, `get_y()`).  
- **special_functions.py** – Provides utilities:
  - `draw_point()` and `draw_line()` for rendering  
  - `lerp()` (linear interpolation between two points)  
  - `bezier_curves()` recursive function to compute Bezier curve points  
  - Predefined colors (`BLACK`, `WHITE`, `GREEN`)  

---

## ⚙️ Requirements

- Python **3.8+**  
- [pygame](https://www.pygame.org/news)  

Install dependencies with:

```bash
pip install pygame
```

---

## ▶️ Usage

Run the program with:

```bash
python main.py
```

### Controls
- **Left Click** – Add a new control point  
- **SPACE** – Toggle animation of the Bezier curve  
- **Close Window** – Quit the program  

---

## ✨ Features

- Add unlimited control points dynamically  
- Recursive *de Casteljau’s algorithm* implementation of Bezier curves  
- Real-time visualization of curve interpolation  
- Trail drawing for animated curve motion  

---


## 📜 License

This project is licensed under the **MIT License** — free to use, modify, and share.
