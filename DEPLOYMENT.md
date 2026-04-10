# Posit Cloud Deployment Instructions

## Prerequisites

1. **Posit Account**: Create a free account at [posit.cloud](https://posit.cloud)
2. **Git Repository**: Ensure your code is pushed to GitHub or similar

## Deployment Steps

### Option 1: Deploy Directly from GitHub

1. Log in to Posit Cloud
2. Click "New Deployment" → "Shiny (Python)"
3. Connect your GitHub account
4. Select your portfolio repository
5. Configure the following:

#### For Data Explorer App
- **Repository Directory**: `shiny-apps/data-explorer`
- **App Name**: `data-explorer`
- **Port**: 3838

#### For Analytics Dashboard
- **Repository Directory**: `shiny-apps/analytics-dashboard`
- **App Name**: `analytics-dashboard`
- **Port**: 3839

### Option 2: Deploy from VS Code

1. Install the Posit Cloud extension
2. Log in with your Posit Cloud account
3. Right-click on each app folder → "Publish to Posit Cloud"

## Environment Variables

Create a `.env` file in the root (not committed to git):

```
POSIT_CLOUD_API_KEY=your_api_key_here
```

## Verification

After deployment:
1. Visit your app URLs:
   - Data Explorer: `https://yourusername.posit.cloud/data-explorer/`
   - Analytics: `https://yourusername.posit.cloud/analytics-dashboard/`
2. Test all interactive features
3. Check app logs for any errors

## Updating Apps

When you push new code:
1. Posit Cloud auto-deploys if auto-deployment is enabled
2. Or manually redeploy through the Posit Cloud dashboard
3. Always test in a development environment first

## Troubleshooting

### App Won't Start
- Check Python version compatibility (3.9+)
- Verify all dependencies in `requirements.txt`
- Check app logs in Posit Cloud dashboard

### Missing Dependencies
- Update `requirements.txt` with new packages
- Reinstall package cache after push

### Performance Issues
- Check Posit Cloud dashboard for resource usage
- Optimize data loading (use caching)
- Consider upgrading instance size

## Related Documentation

- [Shiny for Python Documentation](https://shiny.posit.co/py/)
- [Posit Cloud Documentation](https://docs.posit.cloud/)
- [Quarto Documentation](https://quarto.org)
