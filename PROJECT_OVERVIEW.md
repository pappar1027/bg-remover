# 📦 Background Remover - Project Overview

Complete web application and Python library for AI-powered background removal.

## 🎯 What This Does

Remove backgrounds from images using AI (like remove.bg), either through:
- 🌐 **Web Interface** - Beautiful, user-friendly UI
- 💻 **Command Line** - For batch processing and automation
- 🐍 **Python API** - For integration into your projects

## 🚀 Quick Start

### Option 1: Web App (Easiest)
```bash
cd /Users/yun.zou/scripts/bg-remover
./start_server.sh
# Visit http://localhost:5000
```

### Option 2: Command Line
```bash
source venv/bin/activate
python background_remover.py input.jpg output.png
```

### Option 3: Python API
```python
from background_remover import BackgroundRemover
remover = BackgroundRemover("photo.jpg")
remover.remove("transparent.png")
remover.fill("#FFFFFF", "white_bg.png")
```

## 📁 Project Structure

```
bg-remover/
├── 🌐 WEB APPLICATION
│   ├── app.py                      # Flask web server
│   ├── templates/
│   │   └── index.html             # Beautiful UI
│   ├── uploads/                   # Temp uploads (auto-created)
│   ├── outputs/                   # Processed images (auto-created)
│   └── start_server.sh            # Easy launcher script
│
├── 🐍 CORE LIBRARY
│   └── background_remover.py      # Main processing library
│
├── 📚 DOCUMENTATION
│   ├── README.md                  # Main documentation
│   ├── WEB_APP_GUIDE.md          # Complete web app guide
│   ├── SETUP.md                   # Virtual environment setup
│   └── PROJECT_OVERVIEW.md        # This file
│
└── ⚙️ CONFIGURATION
    ├── requirements.txt           # Python dependencies
    ├── venv/                      # Virtual environment
    └── .gitignore                 # Git exclusions
```

## 🎨 Features

### Web Interface
- ✅ Drag & drop file upload
- ✅ Real-time image preview
- ✅ Two processing modes:
  - Remove background (transparent PNG)
  - Fill with custom color
- ✅ Interactive color picker
- ✅ Instant download
- ✅ Beautiful gradient UI
- ✅ Responsive design

### Python Library
- ✅ Simple API (`remove()` and `fill()` methods)
- ✅ Support for RGB tuples or hex colors
- ✅ PIL/Pillow integration
- ✅ Multiple image format support
- ✅ Alpha matting for hair/edge refinement

### Technical
- ✅ U²-Net AI model (same quality as remove.bg)
- ✅ Local processing (privacy-friendly)
- ✅ Fast processing (~2-5 seconds per image)
- ✅ Supports PNG, JPG, JPEG, GIF, BMP, WEBP
- ✅ Max file size: 16MB

## 📖 Documentation

| File | Purpose |
|------|---------|
| **README.md** | Command-line usage, Python API, installation |
| **WEB_APP_GUIDE.md** | Complete web app documentation |
| **SETUP.md** | Virtual environment setup guide |
| **PROJECT_OVERVIEW.md** | This file - project structure |

## 🔧 Technology Stack

### Backend
- **Python 3.13**
- **Flask 3.1.2** - Web framework
- **rembg 2.0.67** - AI background removal
- **Pillow 12.0.0** - Image processing
- **onnxruntime 1.23.2** - Neural network runtime

### Frontend
- **Pure HTML/CSS/JavaScript** - No frameworks needed
- **Modern CSS** - Gradients, animations, responsive
- **Vanilla JS** - Drag & drop, color picker, AJAX

### AI Model
- **U²-Net** (U-square net)
- **Pre-trained** on diverse image datasets
- **176 MB** model (downloads on first run)

## 🎯 Use Cases

- 👤 **Social Media**: Profile pictures with custom backgrounds
- 🛍️ **E-commerce**: Product photos with white backgrounds
- 📱 **Apps**: Creating transparent app icons/graphics
- 🎬 **Content Creation**: Video thumbnails, marketing materials
- 💼 **Professional**: ID photos, headshots, presentations
- 🎨 **Design**: Graphic design elements, collages

## 📊 Processing Modes

### Mode 1: Remove Only
**Input**: Any image  
**Output**: PNG with transparent background  
**Use For**: Logos, graphics, layering in design tools

### Mode 2: Remove & Fill
**Input**: Any image + color choice  
**Output**: Image with solid colored background  
**Use For**: Profile pics, product photos, presentations

## 🌐 Web App Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Main web interface |
| `/upload` | POST | Process uploaded image |
| `/preview/<filename>` | GET | View processed image |
| `/download/<filename>` | GET | Download result |
| `/cleanup` | POST | Clear temp files |

## 🎨 Common Background Colors

| Color | Hex | RGB | Common Use |
|-------|-----|-----|------------|
| White | `#FFFFFF` | `(255, 255, 255)` | Professional, e-commerce |
| Black | `#000000` | `(0, 0, 0)` | Dramatic, elegant |
| Gray | `#F5F5F5` | `(245, 245, 245)` | Soft, neutral |
| Blue | `#4A90E2` | `(74, 144, 226)` | Corporate, tech |
| Green | `#00D084` | `(0, 208, 132)` | Fresh, eco-friendly |

## 📦 Installation Requirements

All dependencies are already installed in the virtual environment:

```
✓ rembg>=2.0.62          # AI background removal
✓ Pillow>=10.0.0         # Image processing
✓ onnxruntime>=1.15.0    # Neural network runtime
✓ Flask>=3.0.0           # Web framework
✓ Werkzeug>=3.0.0        # WSGI utilities
```

## 🔍 How It Works

1. **Upload**: Image uploaded via web or API
2. **AI Processing**: U²-Net detects foreground/background
3. **Segmentation**: Creates alpha mask for transparency
4. **Color Fill**: (Optional) Composites onto colored background
5. **Output**: Returns processed image

## 🛡️ Privacy & Security

- ✅ **100% Local**: All processing happens on your machine
- ✅ **No Cloud**: Images never leave your computer
- ✅ **No Tracking**: No analytics or data collection
- ⚠️ **Development Server**: Not production-ready (see security notes)

## 🎓 Learning Resources

### For Beginners
1. Start with **WEB_APP_GUIDE.md**
2. Run `./start_server.sh`
3. Upload a test image
4. Experiment with colors

### For Developers
1. Read **README.md** for API docs
2. Check `background_remover.py` source
3. Review `app.py` for Flask integration
4. Integrate into your projects

### For Power Users
1. Use command-line for batch processing
2. Script automation with Python API
3. Customize web UI in `templates/index.html`
4. Adjust processing parameters

## 💡 Tips & Best Practices

1. **Best Images**: Clear subject, contrasting background
2. **Performance**: First image takes longer (model loading)
3. **Quality**: PNG output preserves transparency best
4. **Colors**: White (#FFFFFF) is most common for products
5. **Batch**: Use Python API for processing many images
6. **Memory**: Close other apps for large images

## 🐛 Troubleshooting

### Web App Won't Start
```bash
# Check if venv is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Port Already in Use
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9
```

### Processing Fails
- Check image file is valid
- Ensure file size < 16MB
- First run downloads model (~176MB)

## 📈 Performance

- **Startup Time**: ~2-3 seconds (model loading)
- **First Image**: ~5-10 seconds (initialization)
- **Subsequent Images**: ~2-5 seconds each
- **Memory Usage**: ~1-2GB RAM
- **Storage**: ~200MB (model + dependencies)

## 🔮 Future Enhancements

Potential features for future versions:
- Batch processing UI
- Advanced edge refinement controls
- Multiple AI models (quality vs speed)
- Image preview before processing
- Save/load color presets
- Processing history
- User accounts & galleries
- API rate limiting
- Production deployment guide

## 🤝 Contributing

This is a local project, but you can:
- Customize the UI
- Add new features
- Improve processing
- Extend the API
- Share improvements

## 📄 License

Check individual package licenses:
- rembg: MIT License
- Flask: BSD-3-Clause
- Pillow: HPND License
- See requirements.txt for full list

## 🎉 Ready to Go!

Everything is set up and ready to use. Choose your preferred method:

```bash
# Web App
./start_server.sh

# Command Line
source venv/bin/activate
python background_remover.py --help

# Python
python
>>> from background_remover import BackgroundRemover
>>> remover = BackgroundRemover("photo.jpg")
>>> remover.fill("#FFFFFF", "output.png")
```

Enjoy removing backgrounds! 🚀

