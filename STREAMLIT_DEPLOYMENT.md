# Deployment Instructions for Streamlit

## Local Testing

1. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Streamlit app:**

   ```bash
   streamlit run app.py
   ```

3. The app will open in your browser at `http://localhost:8501`

## Deploy to Streamlit Cloud

### Option 1: Free Deployment (Recommended)

1. **Push to GitHub** (already done ✓)

2. **Create Streamlit account:**
   - Go to https://streamlit.io/cloud
   - Sign up with your GitHub account
   - Authorize Streamlit to access your repositories

3. **Deploy the app:**
   - Click "New app"
   - Select repository: `ahmadislam786/Image-to-Word-Converter`
   - Select branch: `main`
   - Set main file path: `app.py`
   - Click "Deploy"

4. **Configure system dependencies:**
   - Since Tesseract OCR is a system dependency, you need to add it via a `packages.txt` file (already created)

5. Your app will be live at: `https://<your-username>-image-to-word-converter.streamlit.app`

### Option 2: Deploy from GitHub CLI

```bash
git push origin main
# Then deploy via Streamlit Cloud dashboard
```

## System Dependencies

The `packages.txt` file tells Streamlit Cloud to install Tesseract OCR on the server.

## Environment Variables (if needed)

If you need to set environment variables:

1. Go to your app settings in Streamlit Cloud
2. Add secrets in the "Secrets" section
3. Reference them in code with `st.secrets["key"]`

## Troubleshooting

**Issue:** Tesseract not found

- Solution: Streamlit Cloud automatically installs dependencies from `packages.txt`

**Issue:** File upload fails

- Solution: Check `maxUploadSize` in `.streamlit/config.toml` (set to 200 MB)

**Issue:** Slow processing

- Solution: Streamlit Cloud has some resource limitations; consider optimizing image preprocessing

## Monitor Your Deployment

- Check app status: https://share.streamlit.io
- View logs and errors in the dashboard
- Restart app if needed

## Future Improvements

- Add image gallery examples
- Support batch processing
- Add OCR language selection
- Add text editing before Word document generation
