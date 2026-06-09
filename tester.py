def generate_icon_bar_chart_html(analysis):

    print(analysis)
    """
    Generates HTML code for a vertical bar chart with icons.
    Icons are taken from the 'iconTag' field in the input JSON.
    """
    
    if "data" not in analysis or not isinstance(analysis["data"], list):
        raise ValueError("Invalid analysis format")

    # proceed with HTML generation
    #max_usage = max(item['usageCount'] for item in analysis['data'])
    import math
    max_usage = math.ceil(max(item['usageCount'] for item in analysis['data']))

    bars_html = ""
    for item in analysis['data']:
        item_name = item['item']
        usage = item['usageCount']
        color = item.get('color', 'steelblue')
        
        # icon_tag = item.get('iconTag', '<i class="fas fa-square"></i>')
        # icons_html = "".join([icon_tag.replace("</i>",f' style="color:{color};"></i>')
        # for _ in range(int(usage))])
        icon_tag = item.get('iconTag', '<i class="fas fa-square"></i>')
        icons_html = "".join([f'<span class="icon" style="color:{color};">{icon_tag}</span>'for _ in range(int(usage))])



        bars_html += f"""
        <div class="bar-wrapper">
            <div class="usage">{usage}</div>
            <div class="bar">{icons_html}</div>
            <div class="label">{item_name}</div>
        </div>
        """

    html_code = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{analysis['title']}</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.3/css/all.min.css">
<style>
    body {{
        font-family: Arial, sans-serif;
        padding: 20px;
    }}
    h2 {{
        text-align: center;
        margin-bottom: 30px;
    }}
    #chart {{
        display: flex;
        align-items: flex-end;
        gap: 20px;
        position: relative;
        padding-left: 40px;
        border-left: 2px solid #333;
        border-bottom: 2px solid #333;
        padding-bottom: 30px;
    }}
    .bar-wrapper {{
        display: flex;
        flex-direction: column;
        align-items: center;
        position: relative;
    }}
    .bar {{
        display: flex;
        flex-direction: column-reverse;
        align-items: center;
        gap: 2px;
    }}
    .bar i {{
        font-size: 16px;
    }}
    .label {{
        margin-top: 8px;
        font-size: 14px;
        text-align: center;
    }}
    .usage {{
        margin-bottom: 4px;
        font-weight: bold;
        text-align: center;
    }}
    .y-axis {{
        position: absolute;
        left: 0;
        bottom: 30px;
        display: flex;
        flex-direction: column;
        justify-content: flex-end;
        height: 100%;
    }}
    .y-axis span {{
        display: block;
        margin-bottom: 8px;
        font-size: 12px;
    }}
</style>
</head>
<body>
<h2>{analysis['title']}</h2>
<div style="position: relative;">
    <div class="y-axis">
        {"".join([f"<span>{i}</span>" for i in range(max_usage, -1, -1)])}
    </div>
    <div id="chart">
        {bars_html}
    </div>
</div>
</body>
</html>
"""
    return html_code




def generate_icon_pie_chart_html(analysis):

    print(analysis)

    if "data" not in analysis or not isinstance(analysis["data"], list):
        raise ValueError("Invalid analysis format")

    total = sum(item["usageCount"] for item in analysis["data"])
    if total == 0:
        raise ValueError("Total usageCount cannot be zero")

    # Build conic-gradient stops
    gradient_parts = []
    legend_html = []

    current_angle = 0

    for item in analysis["data"]:
        label = item["item"]
        value = item["usageCount"]
        color = item.get("color", "gray")
        icon = item.get("iconTag", '<i class="fas fa-circle"></i>')

        percentage = (value / total) * 100
        angle = percentage * 3.6

        gradient_parts.append(
            f"{color} {current_angle}deg {current_angle + angle}deg"
        )

        current_angle += angle

        legend_html += f"""
        <div class="legend-item">
            <span class="legend-icon" style="color:{color};">{icon}</span>
            <span class="legend-label">{label}</span>
            <span class="legend-value">{percentage:.1f}%</span>
        </div>
        """

    gradient_css = ", ".join(gradient_parts)

    html_code = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{analysis['title']}</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.3/css/all.min.css">

<style>
    body {{
        font-family: Arial, sans-serif;
        padding: 20px;
        text-align: center;
    }}

    h2 {{
        margin-bottom: 30px;
    }}

    .chart-container {{
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 40px;
        flex-wrap: wrap;
    }}

    .pie {{
        width: 260px;
        height: 260px;
        border-radius: 50%;
        background: conic-gradient({gradient_css});
    }}

    .legend {{
        display: flex;
        flex-direction: column;
        gap: 10px;
        text-align: left;
    }}

    .legend-item {{
        display: flex;
        align-items: center;
        gap: 10px;
        font-size: 14px;
    }}

    .legend-icon i {{
        font-size: 18px;
    }}

    .legend-label {{
        min-width: 140px;
    }}

    .legend-value {{
        font-weight: bold;
    }}
</style>
</head>

<body>
<h2>{analysis['title']}</h2>

<div class="chart-container">
    <div class="pie"></div>
    <div class="legend">
        {''.join(legend_html)}
    </div>
</div>

</body>
</html>
"""

    return html_code


analysis = {'title': 'Daily Usage of Media and Activities', 'Chart Type': 'Bar Chart', 'data': [{'item': 'Television', 'usageCount': 50, 'color': 'red', 'iconTag': '<i class="fas fa-tv"></i>'}, {'item': 'Music Streaming', 'usageCount': 35, 'color': 'blue', 'iconTag': '<i class="fas fa-music"></i>'}, {'item': 'Online Shopping', 'usageCount': 26, 'color': 'green', 'iconTag': '<i class="fas fa-shopping-cart"></i>'}, {'item': 'Cooking', 'usageCount': 45, 'color': 'orange', 'iconTag': '<i class="fas fa-utensils"></i>'}, {'item': 'Exercise/Fitness', 'usageCount': 10, 'color': 'purple', 'iconTag': '<i class="fas fa-dumbbell"></i>'}]}
code = generate_icon_bar_chart_html(analysis)
print(code)
