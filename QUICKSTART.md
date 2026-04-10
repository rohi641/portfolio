# 🚀 Quick Start Guide

## Project Overview

You now have a complete portfolio project with:
- ✅ **Quarto Website** - Professional portfolio website
- ✅ **Shiny for Python Apps** - 2 interactive dashboards
- ✅ **Posit Cloud Ready** - Configured for cloud deployment
- ✅ **Git Repository** - All code version controlled

## Getting Started (5 minutes)

### 1. Set Up Environment

```bash
cd c:\Users\benedek\portfolio-1

# Run setup script (Windows)
python setup.py

# Or manually:
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Preview Website Locally

```bash
quarto preview
# Opens at http://localhost:3104
```

### 3. Run Shiny Apps (in separate terminals)

**Data Explorer:**
```bash
cd shiny-apps\data-explorer
shiny run app.py
# Opens at http://localhost:8000
```

**Analytics Dashboard:**
```bash
cd shiny-apps\analytics-dashboard
shiny run app.py
# Opens at http://localhost:8001
```

## Project Structure

```
portfolio-1/
├── _quarto.yml                 # Website config
├── index.qmd, about.qmd, etc.  # Website pages
├── styles.css                  # Custom styling
├── shiny-apps/                 # Interactive apps
│   ├── data-explorer/          # Data filtering & viz
│   └── analytics-dashboard/    # KPI tracking
├── blog/posts/                 # Blog articles
├── data/                       # Sample datasets
├── requirements.txt            # Python packages
└── DEPLOYMENT.md              # Cloud deployment guide
```

## File Descriptions

| File | Purpose |
|------|---------|
| `_quarto.yml` | Controls website layout, navbar, themes |
| `*.qmd` | Website pages (write in Markdown) |
| `index.qmd` | Home page |
| `about.qmd` | About me page |
| `projects.qmd` | Projects showcase |
| `blog/index.qmd` | Blog listing page |
| `blog/posts/` | Individual blog post files |
| `styles.css` | Custom CSS styling |
| `shiny-apps/data-explorer/` | First interactive app |
| `shiny-apps/analytics-dashboard/` | Second interactive app |
| `requirements.txt` | Python dependencies |
| `setup.py` | Automated environment setup |
| `DEPLOYMENT.md` | Instructions for Posit Cloud |

## Customization

### Update Website Content
- Edit `.qmd` files with Markdown/Quarto syntax
- Modify `_quarto.yml` for navigation, themes, etc.
- Update `styles.css` for custom styling
- Changes visible instantly with `quarto preview`

### Modify Shiny Apps
- Edit `.py` files in `shiny-apps/`
- Reload browser to see changes (auto-reload enabled)
- Add packages to `requirements.txt` before deployment

### Add Blog Posts
1. Create `blog/posts/YYYY-MM-DD-title.qmd`
2. Add YAML frontmatter (copy from existing posts)
3. Write content in Markdown
4. Automatically appears on blog page

### Add Data
1. Place CSV files in `data/`
2. Load in apps: `pd.read_csv('../../data/file.csv')`

## Deploy to Posit Cloud

1. **Connect Repository**
   - Go to https://posit.cloud
   - Click "New Deployment"
   - Select GitHub repository

2. **Deploy Shiny Apps**
   - Create app for `shiny-apps/data-explorer`
   - Create app for `shiny-apps/analytics-dashboard`

3. **Deploy Website**
   - Deploy Quarto from main branch

4. **Get URLs**
   - Website: `yourname.posit.cloud`
   - Apps: `yourname.posit.cloud/data-explorer`, etc.

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

## Common Commands

```bash
# Website
quarto preview              # Preview locally
quarto render              # Build static site
quarto publish posit       # Deploy to Posit

# Shiny Apps
shiny run app.py          # Run with auto-reload
shiny run app.py --port 8001  # Use different port

# Git
git add .                  # Stage changes
git commit -m "..."       # Commit
git push                  # Push to GitHub

# Python
pip install -r requirements.txt   # Install/update deps
pip freeze > requirements.txt     # Update requirements
```

## Troubleshooting

**Quarto not found?**
```bash
pip install quarto
# Or download from https://quarto.org
```

**Port already in use?**
```bash
shiny run app.py --port 8080  # Use different port
```

**Dependencies missing?**
```bash
pip install -r requirements.txt
pip install -r shiny-apps/data-explorer/requirements.txt
```

**Git issues?**
```bash
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

## Next Steps

1. ✏️ Update `about.qmd` with your bio
2. 📝 Add more blog posts in `blog/posts/`
3. 📊 Create your own Shiny apps
4. 🔗 Update links in pages (GitHub, LinkedIn, etc.)
5. 🎨 Customize `styles.css` to your preferences
6. 🚀 Deploy to Posit Cloud

## Useful Resources

- **Quarto**: https://quarto.org/docs/
- **Shiny for Python**: https://shiny.posit.co/py/
- **Posit Cloud**: https://docs.posit.cloud/
- **Python**: https://docs.python.org/3/
- **Pandas**: https://pandas.pydata.org/
- **Plotly**: https://plotly.com/python/

## Support

For questions or issues:
1. Check the relevant documentation
2. Review [DEPLOYMENT.md](DEPLOYMENT.md) for deployment issues
3. Check app logs: `shiny run app.py` shows errors
4. Posit Cloud dashboard has detailed logs

---

**Happy building! 🎉**

Your portfolio project is ready to customize and deploy.
Start with editing `index.qmd` and exploring the Shiny apps!
