# 📊 Data Science Portfolio

A modern portfolio website built with [Quarto](https://quarto.org) and interactive dashboards using [Shiny for Python](https://shiny.posit.co/py/), deployed on [Posit Cloud](https://posit.cloud).

## 🎯 Features

- **Professional Website**: Built with Quarto for fast, responsive documentation
- **Interactive Dashboards**: Shiny for Python applications for data exploration and visualization
- **GitHub Integration**: Automatically display your GitHub repositories on the projects page
- **Live Deployment**: Hosted on Posit Cloud with automatic deployment from Git
- **Version Control**: All code synced to GitHub for collaboration and tracking
- **Modern Design**: Responsive UI with dark mode support and interactive charts
- **OOP Architecture**: Object-oriented design for maintainable and scalable code

## 📁 Project Structure

```
portfolio-1/
├── _quarto.yml              # Quarto configuration
├── index.qmd                # Home page
├── about.qmd                # About page
├── projects.qmd             # Projects showcase with GitHub integration
├── styles.css               # Custom styling with GitHub project cards
│
├── shiny-apps/              # Interactive applications (OOP architecture)
│   ├── utils.py             # Shared utilities: DataManager, AnalyticsEngine, GitHubProjectManager
│   ├── data-explorer/       # Data exploration dashboard
│   │   ├── app.py          # OOP-based Shiny application
│   │   └── requirements.txt # Python dependencies
│   │
│   └── analytics-dashboard/ # Analytics and KPI tracking
│       ├── app.py          # OOP-based Shiny application
│       └── requirements.txt # Python dependencies
│
├── blog/                    # Blog posts
│   └── posts/              # Individual blog post files
│
├── data/                    # Sample datasets
│   └── sample_data.csv     # Example data
│
├── requirements.txt         # Project-wide dependencies
├── test_github.py          # GitHub integration test script
├── setup.py                # OOP-based setup utilities
├── DEPLOYMENT.md           # Deployment instructions
└── README.md              # This file
```

## 🚀 Quick Start

### Local Development

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd portfolio-1
   ```

2. **Set up Python environment**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   # or
   source venv/bin/activate      # On macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Preview Quarto website locally**
   ```bash
   quarto preview
   ```
   The website opens at `http://localhost:3104`

5. **Run individual Shiny apps**
   ```bash
   # Data Explorer
   cd shiny-apps/data-explorer
   shiny run app.py
   
   # Analytics Dashboard (in another terminal)
   cd shiny-apps/analytics-dashboard
   shiny run app.py
   ```

## � GitHub Integration Setup

To automatically display your GitHub projects on the Projects page:

1. **Update your GitHub username** in `projects.qmd`:
   ```python
   github_username = "rohi641"  # Replace with your username
   ```

2. **Optional: Add GitHub token** for higher API rate limits:
   - Create a personal access token at: https://github.com/settings/tokens
   - Add it to the code: `GitHubProjectManager(username, token="your_token_here")`

3. **Test the integration**:
   ```bash
   python test_github.py
   ```

The Projects page will automatically fetch and display your public repositories with descriptions, languages, star counts, and last update information.

## �📱 Applications

### Data Explorer
- **Location**: `/shiny-apps/data-explorer/`
- **Features**: 
  - Interactive data filtering
  - Dynamic visualizations
  - Data summary statistics
  - Table view

### Analytics Dashboard
- **Location**: `/shiny-apps/analytics-dashboard/`
- **Features**:
  - KPI tracking
  - Time-series trends
  - Date range filtering
  - Multi-metric comparison

## 🌐 Deployment

### Posit Cloud

Deploy your apps and website to Posit Cloud:

1. Create an account at [posit.cloud](https://posit.cloud)
2. Connect your GitHub repository
3. Deploy each Shiny app separately
4. Publish the Quarto website

**Detailed instructions**: See [DEPLOYMENT.md](DEPLOYMENT.md)

**Live URLs** (after deployment):
- Website: `https://yourusername.posit.cloud/`
- Data Explorer: `https://yourusername.posit.cloud/data-explorer/`
- Analytics Dashboard: `https://yourusername.posit.cloud/analytics-dashboard/`

## 📚 Technologies Used

### Frontend & Visualization
- **Quarto**: Documentation and website generation
- **Shiny for Python**: Interactive web applications
- **Plotly**: Interactive visualizations
- **Matplotlib/Seaborn**: Statistical graphics

### Backend & Data Processing
- **Python 3.9+**: Core programming language
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **Scikit-learn**: Machine learning utilities
- **Requests**: HTTP library for GitHub API integration

### Architecture & Design
- **Object-Oriented Programming**: Modular classes for DataManager, AnalyticsEngine, GitHubProjectManager
- **Separation of Concerns**: UI, Logic, and Data layers in Shiny apps
- **Error Handling**: Comprehensive logging and graceful failure handling
- **Caching**: Data and API response caching for performance

### Deployment & DevOps
- **Posit Cloud**: Hosting and deployment platform
- **GitHub**: Version control
- **Git**: Source code management

## 🔧 Customization

### Update Website Content
1. Edit `.qmd` files (Quarto markdown)
2. Modify `_quarto.yml` for site configuration
3. Update `styles.css` for styling
4. Run `quarto preview` to test locally

### Create New Shiny Apps
1. Create a new directory in `shiny-apps/`
2. Add `app.py` with Shiny application code
3. Add `requirements.txt` with dependencies
4. Test locally with `shiny run app.py`
5. Deploy to Posit Cloud

### Add Blog Posts
1. Create `.qmd` files in `blog/posts/`
2. Add YAML frontmatter with metadata
3. Write in Markdown or Quarto syntax
4. Posts automatically appear on blog page

## 📊 Sample Data

Sample data is stored in `data/sample_data.csv`. 

To use your own data:
1. Add CSV files to the `data/` directory
2. Update app.py to load your data
3. Commit and push changes
4. Posit Cloud auto-deploys (if enabled)

## 🐛 Troubleshooting

### Quarto Preview Not Working
```bash
# Install Quarto if not present
# macOS: brew install quarto
# Windows: Download from https://quarto.org/docs/getting-started/installation.html

# Or use Docker
docker run --rm -v $(pwd):/workspace -p 3104:3104 ghcr.io/quarto-dev/quarto-docker quarto preview
```

### Shiny App Won't Start
```bash
# Check Python version
python --version  # Should be 3.9+

# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Check for port conflicts
# Default Shiny port is 8000, try: shiny run app.py --port 8001
```

### Deployment Issues
See [DEPLOYMENT.md](DEPLOYMENT.md#troubleshooting) for detailed troubleshooting steps.

## 🤝 Contributing

To contribute to your portfolio:

1. Create a new branch: `git checkout -b feature-name`
2. Make your changes
3. Commit: `git commit -am 'Add new feature'`
4. Push: `git push origin feature-name`
5. Submit a pull request

## 📈 Performance Tips

- **Lazy Load Data**: Load data only when needed in Shiny apps
- **Cache Results**: Use Shiny's reactive caching for expensive computations
- **Optimize Visualizations**: Pre-render complex plots or use Plotly for efficiency
- **Monitor Resource Usage**: Check Posit Cloud dashboard for CPU/memory usage

## 🔐 Security

- Never commit sensitive data (API keys, passwords)
- Use environment variables via `.env` file (add to `.gitignore`)
- Validate all user inputs in Shiny apps
- Keep dependencies updated: `pip list --outdated`

## 📝 License

This project is open source. Add a LICENSE file to specify your preferred license.

## 📞 Support

For issues and questions:
- **Quarto**: [quarto.org/docs](https://quarto.org/docs)
- **Shiny for Python**: [shiny.posit.co/py](https://shiny.posit.co/py)
- **Posit Cloud**: [docs.posit.cloud](https://docs.posit.cloud)

## 🔗 Links

- [GitHub Repository](#) - Replace with your repo URL
- [Live Website](#) - Replace with your Posit Cloud URL
- [LinkedIn](#) - Your professional profile
- [Twitter](#) - Your social media

---

**Last Updated**: 2024  
**Built with** ❤️ **using Python, Quarto, and Shiny**
