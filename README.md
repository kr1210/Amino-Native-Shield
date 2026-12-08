# Amino Native Shield

This repository contains the complete source code for the Amino Native e-book training website (www.amino-native.com).

## Website Description
Amino Native sells practical training guides and courses for adults focusing on strength, adult gymnastics, mobility, and nutrition. The website features e-books, video courses, and training programs.

## Products Featured
- **Ring Foundations** - Gymnastics rings training guide ($32)
- **The Handstand Notebook** - Handstand progression guide ($24)  
- **Bodyweight Base** - Calisthenics program ($29)
- **Barbell Basics for Busy People** - Strength training program ($27)
- **Kitchen Rules** - Nutrition and cooking guide ($22)
- **Mobility in Ten** - Mobility routines guide ($16)
- **Strength Foundations Course** - Self-paced video course ($129)
- **Adult Gymnastics Course** - 6-week video course ($149)

## Technical Details
- **Static Site Generator**: Python-based build system (`build.py`)
- **Hosting**: Cloudflare Pages (via Wrangler)
- **Content**: Generated HTML/CSS/JS static files
- **Images**: Product and hero images in multiple formats

## Build Instructions
```bash
python3 build.py
```
The site is generated into the `site/` directory.

## Deployment
The site is currently deployed to Cloudflare Pages at www.amino-native.com. To redeploy:
1. Run `python3 build.py` to generate updated site
2. Deploy via Wrangler or Cloudflare Pages dashboard

## Contact Information
- **Address**: 2560 King Arthur Blvd, Lewisville, TX 75056, United States
- **Phone**: +1 214 899 0033
- **Email**: team@amino-native.com

## Note
This repository contains the actual e-book training site for Amino Native, which serves as the shield site for payment processing purposes.