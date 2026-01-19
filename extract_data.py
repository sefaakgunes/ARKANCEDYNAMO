from bs4 import BeautifulSoup
import json
import re

# Read the HTML file
with open('index.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

soup = BeautifulSoup(html_content, 'html.parser')
slides = soup.find_all('section', class_='slide')

data = []

for slide in slides:
    slide_id = slide.get('id')
    slide_data = {'id': slide_id}
    
    # Check for specific classes/structures to determine type
    content_div = slide.find('div', class_='content')
    
    if not content_div:
        # Maybe special slide like intro?
        if slide.find('div', class_='intro-content'):
             # Handle intro separately or mark as generic
             pass
        continue

    # Get Title
    title_elem = content_div.find('h2', class_='section-title') or \
                 content_div.find('h1') or \
                 slide.find('h2') # fallback
                 
    if title_elem:
        slide_data['title'] = title_elem.get_text(strip=True)

    # Determine Type based on content structure
    tech_grid = content_div.find('div', class_='tech-grid')
    if tech_grid:
        slide_data['type'] = 'technical'
        
        # Get Image if exists
        img = tech_grid.find('img')
        if img:
            slide_data['image'] = img.get('src')
            
        # Get Content text (paragraphs, lists)
        text_card = tech_grid.find_all('div', class_='tech-card')[1] if len(tech_grid.find_all('div', class_='tech-card')) > 1 else tech_grid
        
        # Extract HTML content of the text area to preserve formatting like specific colors/bolds
        # But for JSON, maybe safer to keep innerHTML of the text column?
        if text_card:
             # We will store the innerHTML of the right side to be flexible
             slide_data['htmlContent'] = str(text_card.encode_contents().decode('utf-8'))
             
    elif 'about-container' in str(content_div):
        slide_data['type'] = 'bio'
        # Extract specific bio fields manually later or just dump html
        slide_data['htmlContent'] = str(content_div.encode_contents().decode('utf-8'))
        
    elif 'curriculum-grid' in str(content_div):
        slide_data['type'] = 'curriculum'
        slide_data['htmlContent'] = str(content_div.encode_contents().decode('utf-8'))
        
    else:
        # Standard/Generic Slide
        slide_data['type'] = 'standard'
        # content_div content
        slide_data['htmlContent'] = str(content_div.encode_contents().decode('utf-8'))

    data.append(slide_data)

# Output only the first few to check structure
print(json.dumps(data[:3], indent=4, ensure_ascii=False))

# We will write this to a js file later
