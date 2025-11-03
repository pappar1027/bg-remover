# 🌐 Web App Guide - Background Remover

A beautiful, easy-to-use web interface for removing backgrounds from images!

## 🚀 Quick Start

### 1. Activate Virtual Environment

```bash
cd /Users/yun.zou/scripts/bg-remover
source venv/bin/activate
```

### 2. Start the Server

```bash
python app.py
```

You should see:
```
🚀 Background Remover Web App Starting...
📍 Server running at: http://localhost:5000
📸 Upload images and remove backgrounds!
⌨️  Press CTRL+C to stop the server
```

### 3. Open in Browser

Visit: **http://localhost:5000**

The web interface will open with a beautiful, modern UI!

## 🎨 Features

### ✨ Two Processing Modes

1. **Remove Only** - Creates a transparent PNG (perfect for logos, product photos)
2. **Remove & Fill Color** - Removes background and fills with your chosen color

### 🎯 Key Features

- ✅ Drag & drop or click to upload
- ✅ Real-time preview of processed images
- ✅ Color picker for custom backgrounds
- ✅ Instant download of results
- ✅ Support for multiple image formats (PNG, JPG, JPEG, GIF, BMP, WEBP)
- ✅ Maximum file size: 16MB
- ✅ Beautiful, responsive UI
- ✅ Loading indicators for better UX

## 📖 How to Use

### Step-by-Step Tutorial

1. **Upload Image**
   - Click the upload area or drag & drop an image
   - Supported formats: PNG, JPG, JPEG, GIF, BMP, WEBP
   - Max size: 16MB

2. **Choose Processing Mode**
   - **Remove Only**: Gets transparent background (PNG)
   - **Remove & Fill Color**: Gets colored background

3. **Pick Color (if filling)**
   - Use the color picker for visual selection
   - Or enter hex code directly (e.g., #FF5733)

4. **Process Image**
   - Click "Process Image" button
   - Wait a few seconds for AI processing
   - See the magic happen! ✨

5. **Download Result**
   - Preview your processed image
   - Click "Download Image" to save
   - Or process another image

## 🎨 Popular Color Options

Quick reference for common background colors:

| Color | Hex Code | Use Case |
|-------|----------|----------|
| White | `#FFFFFF` | Clean, professional |
| Black | `#000000` | Dramatic, elegant |
| Light Gray | `#F5F5F5` | Soft, neutral |
| Blue | `#4A90E2` | Modern, cool |
| Green | `#00D084` | Fresh, natural |
| Red | `#FF5733` | Bold, attention-grabbing |
| Yellow | `#FFD700` | Bright, cheerful |
| Purple | `#764BA2` | Creative, luxury |

## 🏗️ Architecture

### Backend (Flask)
- `app.py` - Main Flask application
- Routes:
  - `/` - Main page
  - `/upload` - Process images (POST)
  - `/preview/<filename>` - Preview processed image
  - `/download/<filename>` - Download result
  - `/cleanup` - Clear temp files (POST)

### Frontend
- `templates/index.html` - Beautiful single-page application
- Pure JavaScript (no frameworks needed)
- Responsive CSS with gradient design
- Drag & drop support
- Real-time color picker

### File Structure
```
bg-remover/
├── app.py                  # Flask server
├── background_remover.py   # Core processing logic
├── templates/
│   └── index.html         # Web UI
├── uploads/               # Temporary uploaded files (auto-created)
├── outputs/               # Processed images (auto-created)
├── venv/                  # Virtual environment
└── requirements.txt       # Dependencies
```

## 🔧 Configuration

### Change Port

Edit `app.py` (last line):
```python
app.run(debug=True, host='0.0.0.0', port=5000)  # Change 5000 to your port
```

### Change Max File Size

Edit `app.py`:
```python
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # Change to desired size in bytes
```

### Enable/Disable Debug Mode

```python
app.run(debug=False, host='0.0.0.0', port=5000)  # Set debug=False for production
```

## 🌐 Network Access

### Access from Other Devices

The server runs on `0.0.0.0`, meaning it's accessible from other devices on your network:

1. Find your computer's IP address:
   ```bash
   # On macOS
   ifconfig | grep "inet "
   
   # Look for something like 192.168.1.xxx
   ```

2. On another device, visit:
   ```
   http://YOUR_IP_ADDRESS:5000
   ```

3. Example: `http://192.168.1.100:5000`

**Note**: Make sure your firewall allows incoming connections on port 5000.

## 🐛 Troubleshooting

### Port Already in Use

If you see "Address already in use":
```bash
# Kill the process using port 5000
lsof -ti:5000 | xargs kill -9

# Or change the port in app.py
```

### "Module not found" Error

```bash
# Make sure venv is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Images Not Processing

1. Check file format is supported
2. Ensure file size is under 16MB
3. Check server logs in terminal for errors
4. First run downloads AI model (~176MB) - be patient!

### Slow Processing

- First image is always slower (model loading)
- Large images take longer
- Processing time: typically 2-10 seconds per image

## 🧹 Cleanup

### Manual Cleanup

Files in `uploads/` and `outputs/` folders are kept for review. To clean manually:

```bash
rm -rf uploads/* outputs/*
```

### Auto-Cleanup (Coming Soon)

Future versions will include automatic cleanup options.

## 🔒 Security Notes

⚠️ **Important**: This is a local development server. Do NOT expose it to the public internet without proper security measures:

- No authentication/authorization
- No rate limiting
- Debug mode enabled by default
- File validation is basic

For production use, consider:
- Adding user authentication
- Implementing rate limiting
- Using a production WSGI server (gunicorn, uWSGI)
- Adding proper error handling
- Implementing file sanitization
- Using HTTPS

## 📊 API Endpoints (For Developers)

### POST /upload
Upload and process an image.

**Form Data:**
- `file`: Image file (required)
- `action`: "remove" or "fill" (required)
- `color`: Hex color code (required if action="fill")

**Response:**
```json
{
  "success": true,
  "filename": "nobg_image.png",
  "message": "Image processed successfully!"
}
```

### GET /preview/<filename>
Get processed image for preview.

### GET /download/<filename>
Download processed image.

## 💡 Tips & Tricks

1. **Best Results**: Use images with clear subjects and contrasting backgrounds
2. **Transparent PNGs**: Choose "Remove Only" for graphics/logos
3. **Profile Photos**: Use "Fill Color" with professional colors
4. **Product Photos**: White background (#FFFFFF) is standard for e-commerce
5. **Batch Processing**: Open multiple browser tabs for parallel processing

## 🎯 Use Cases

- 👤 Profile pictures for social media
- 🛍️ Product photos for online stores
- 📄 ID/passport photos
- 🎨 Graphic design elements
- 📱 App screenshots
- 🎬 Video thumbnails
- 💼 Professional headshots

## 📝 Example Workflow

```bash
# 1. Start server
cd /Users/yun.zou/scripts/bg-remover
source venv/bin/activate
python app.py

# 2. Open browser → http://localhost:5000

# 3. Upload your image

# 4. Choose mode & color

# 5. Process & download

# 6. Stop server when done (CTRL+C)
```

## 🎉 That's It!

You now have a fully functional web-based background remover running locally on your machine. Enjoy! 🚀

---

**Need Help?** Check the main README.md for more details about the core library.

