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


def generate_icon_line_chart_html(analysis):
    """
    Generates HTML code for a line chart. Each category becomes a point on
    the line, plotted using its semantic icon, connected by an SVG polyline.
    """

    print(analysis)

    if "data" not in analysis or not isinstance(analysis["data"], list):
        raise ValueError("Invalid analysis format")

    import math

    data = analysis['data']
    n = len(data)
    max_usage = math.ceil(max(item['usageCount'] for item in data))
    if max_usage == 0:
        max_usage = 1

    chart_width = 600
    chart_height = 400
    padding = 40

    points = []
    icons_html = ""
    labels_html = ""

    for idx, item in enumerate(data):
        usage = item['usageCount']
        color = item.get('color', 'steelblue')
        icon_tag = item.get('iconTag', '<i class="fas fa-circle"></i>')
        label = item['item']

        x = padding + (idx * (chart_width - 2 * padding) / max(n - 1, 1)) if n > 1 else chart_width / 2
        y = chart_height - padding - (usage / max_usage) * (chart_height - 2 * padding)

        points.append(f"{x},{y}")

        icons_html += f"""
        <div class="point-icon" style="left:{x}px; top:{y}px; color:{color};">
            {icon_tag}
            <div class="point-value">{usage}</div>
        </div>
        """

        labels_html += f"""
        <div class="x-label" style="left:{x}px;">{label}</div>
        """

    polyline_points = " ".join(points)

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
    #chart-container {{
        position: relative;
        width: {chart_width}px;
        height: {chart_height + 40}px;
        margin: 0 auto;
        border-left: 2px solid #333;
        border-bottom: 2px solid #333;
    }}
    .point-icon {{
        position: absolute;
        transform: translate(-50%, -50%);
        font-size: 18px;
        text-align: center;
    }}
    .point-value {{
        font-size: 12px;
        font-weight: bold;
        color: #333;
        margin-top: 2px;
    }}
    .x-label {{
        position: absolute;
        top: {chart_height}px;
        transform: translate(-50%, 10px);
        font-size: 12px;
        text-align: center;
        white-space: nowrap;
    }}
    svg {{
        position: absolute;
        top: 0;
        left: 0;
    }}
</style>
</head>
<body>
<h2>{analysis['title']}</h2>
<div id="chart-container">
    <svg width="{chart_width}" height="{chart_height}">
        <polyline points="{polyline_points}" fill="none" stroke="#333" stroke-width="2"/>
    </svg>
    {icons_html}
    {labels_html}
</div>
</body>
</html>
"""
    return html_code


def generate_icon_scatter_chart_html(analysis):
    """
    Generates HTML code for a scatter plot. Each category is plotted as an
    individual icon marker at a position determined by its usageCount, with
    no connecting line between points.
    """

    print(analysis)

    if "data" not in analysis or not isinstance(analysis["data"], list):
        raise ValueError("Invalid analysis format")

    import math

    data = analysis['data']
    n = len(data)
    max_usage = math.ceil(max(item['usageCount'] for item in data))
    if max_usage == 0:
        max_usage = 1

    chart_width = 600
    chart_height = 400
    padding = 40

    points_html = ""
    labels_html = ""

    for idx, item in enumerate(data):
        usage = item['usageCount']
        color = item.get('color', 'steelblue')
        icon_tag = item.get('iconTag', '<i class="fas fa-circle"></i>')
        label = item['item']

        x = padding + (idx * (chart_width - 2 * padding) / max(n - 1, 1)) if n > 1 else chart_width / 2
        y = chart_height - padding - (usage / max_usage) * (chart_height - 2 * padding)

        points_html += f"""
        <div class="scatter-icon" style="left:{x}px; top:{y}px; color:{color};">
            {icon_tag}
            <div class="point-value">{usage}</div>
        </div>
        """

        labels_html += f"""
        <div class="x-label" style="left:{x}px;">{label}</div>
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
    #chart-container {{
        position: relative;
        width: {chart_width}px;
        height: {chart_height + 40}px;
        margin: 0 auto;
        border-left: 2px solid #333;
        border-bottom: 2px solid #333;
    }}
    .scatter-icon {{
        position: absolute;
        transform: translate(-50%, -50%);
        font-size: 20px;
        text-align: center;
    }}
    .point-value {{
        font-size: 12px;
        font-weight: bold;
        color: #333;
        margin-top: 2px;
    }}
    .x-label {{
        position: absolute;
        top: {chart_height}px;
        transform: translate(-50%, 10px);
        font-size: 12px;
        text-align: center;
        white-space: nowrap;
    }}
</style>
</head>
<body>
<h2>{analysis['title']}</h2>
<div id="chart-container">
    {points_html}
    {labels_html}
</div>
</body>
</html>
"""
    return html_code


def generate_icon_box_chart_html(analysis):
    """
    Generates HTML code for a box (box-and-whisker) plot. Since the source
    data only carries a single usageCount per category, a symmetric spread
    is derived around that value (median) purely for visual representation
    of a distribution: whiskers at +/-30%, box (IQR) at +/-15%.
    """

    print(analysis)

    if "data" not in analysis or not isinstance(analysis["data"], list):
        raise ValueError("Invalid analysis format")

    import math

    data = analysis['data']
    max_usage = math.ceil(max(item['usageCount'] for item in data))
    if max_usage == 0:
        max_usage = 1

    chart_height = 400
    plot_height = chart_height - 60
    box_width = 60

    boxes_html = ""
    for item in data:
        usage = item['usageCount']
        color = item.get('color', 'steelblue')
        icon_tag = item.get('iconTag', '<i class="fas fa-square"></i>')
        label = item['item']

        median = usage
        q1 = usage * 0.85
        q3 = usage * 1.15
        min_v = usage * 0.7
        max_v = usage * 1.3

        def to_px(v):
            return (v / max_usage) * plot_height

        box_bottom = to_px(q1)
        box_top = to_px(q3)
        median_pos = to_px(median)
        whisker_top = to_px(max_v)
        whisker_bottom = to_px(min_v)

        boxes_html += f"""
        <div class="box-wrapper">
            <div class="icon-label" style="color:{color};">{icon_tag}</div>
            <div class="box-plot" style="height:{plot_height}px;">
                <div class="whisker-line" style="height:{whisker_top - whisker_bottom}px; bottom:{whisker_bottom}px;"></div>
                <div class="box" style="height:{box_top - box_bottom}px; bottom:{box_bottom}px; background:{color};">
                    <div class="median-line" style="bottom:{median_pos - box_bottom}px;"></div>
                </div>
            </div>
            <div class="label">{label}</div>
            <div class="usage">{usage}</div>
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
        gap: 40px;
        justify-content: center;
        border-left: 2px solid #333;
        border-bottom: 2px solid #333;
        padding: 20px 20px 30px 40px;
    }}
    .box-wrapper {{
        display: flex;
        flex-direction: column;
        align-items: center;
        width: {box_width}px;
    }}
    .icon-label {{
        font-size: 20px;
        margin-bottom: 6px;
    }}
    .box-plot {{
        position: relative;
        width: {box_width}px;
    }}
    .whisker-line {{
        position: absolute;
        left: 50%;
        width: 2px;
        background: #333;
        transform: translateX(-50%);
    }}
    .box {{
        position: absolute;
        left: 0;
        width: 100%;
        border: 1px solid #333;
        opacity: 0.7;
    }}
    .median-line {{
        position: absolute;
        left: 0;
        width: 100%;
        height: 2px;
        background: #000;
    }}
    .label {{
        margin-top: 8px;
        font-size: 14px;
        text-align: center;
    }}
    .usage {{
        font-weight: bold;
        font-size: 13px;
        margin-top: 2px;
    }}
</style>
</head>
<body>
<h2>{analysis['title']}</h2>
<div id="chart">
    {boxes_html}
</div>
</body>
</html>
"""
    return html_code


analysis = {'title': 'Daily Usage of Media and Activities', 'Chart Type': 'Bar Chart', 'data': [{'item': 'Television', 'usageCount': 50, 'color': 'red', 'iconTag': '<i class="fas fa-tv"></i>'}, {'item': 'Music Streaming', 'usageCount': 35, 'color': 'blue', 'iconTag': '<i class="fas fa-music"></i>'}, {'item': 'Online Shopping', 'usageCount': 26, 'color': 'green', 'iconTag': '<i class="fas fa-shopping-cart"></i>'}, {'item': 'Cooking', 'usageCount': 45, 'color': 'orange', 'iconTag': '<i class="fas fa-utensils"></i>'}, {'item': 'Exercise/Fitness', 'usageCount': 10, 'color': 'purple', 'iconTag': '<i class="fas fa-dumbbell"></i>'}]}
code = generate_icon_bar_chart_html(analysis)
print(code)
