import os

OUTDIR = os.path.dirname(os.path.abspath(__file__))

def get_header():
    return '<?xml version="1.0" encoding="UTF-8"?>\n<mxfile><diagram name="Page-1"><mxGraphModel dx="1000" dy="1000" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="827" pageHeight="1169" math="0" shadow="0"><root>\n<mxCell id="0" />\n<mxCell id="1" parent="0" />\n'

def get_footer():
    return '</root></mxGraphModel></diagram></mxfile>\n'

def node(id, text, x, y, w, h, shape="process"):
    style = "rounded=0;whiteSpace=wrap;html=1;"
    if shape == "start" or shape == "end":
        style = "ellipse;whiteSpace=wrap;html=1;"
    elif shape == "decision":
        style = "rhombus;whiteSpace=wrap;html=1;"
    return f'<mxCell id="{id}" value="{text}" style="{style}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry" /></mxCell>\n'

def edge(id, source, target, text="", exitX=None, exitY=None, entryX=None, entryY=None, waypoints=None):
    route = []
    if waypoints:
        route.append('<Array as="points">')
        for wx, wy in waypoints:
            route.append(f'<mxPoint x="{wx}" y="{wy}" />')
        route.append('</Array>')
    route_xml = "".join(route)
    
    style = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"
    if exitX is not None and exitY is not None:
         style += f"exitX={exitX};exitY={exitY};exitDx=0;exitDy=0;"
    if entryX is not None and entryY is not None:
         style += f"entryX={entryX};entryY={entryY};entryDx=0;entryDy=0;"
    
    edge_xml = f'<mxCell id="{id}" style="{style}" edge="1" parent="1" source="{source}" target="{target}"><mxGeometry relative="1" as="geometry">{route_xml}</mxGeometry></mxCell>\n'
    
    if text:
        edge_xml += f'<mxCell id="{id}_lbl" value="{text}" style="edgeLabel;html=1;align=center;verticalAlign=middle;resizable=0;points=[];" vertex="1" connectable="0" parent="{id}"><mxGeometry x="-0.2" relative="1" as="geometry"><mxPoint as="offset" /></mxGeometry></mxCell>\n'
        
    return edge_xml

def create_stack_drawio():
    xml = get_header()
    
    # Nodes
    xml += node("N1", "Початок&lt;br&gt;get_max()", 220, 20, 160, 60, "start")
    xml += node("N2", "temp_stack = Stack()&lt;br&gt;max_val = -inf", 200, 120, 200, 60, "process")
    xml += node("N3", "not is_empty()?", 200, 220, 200, 80, "decision")
    xml += node("N4", "val = pop()", 240, 340, 120, 60, "process")
    xml += node("N5", "val &gt; max_val?", 200, 440, 200, 80, "decision")
    xml += node("N6", "max_val = val", 240, 560, 120, 60, "process")
    xml += node("N7", "temp_stack.push(val)", 220, 660, 160, 60, "process")
    xml += node("N8", "not temp_stack.is_empty()?", 180, 800, 240, 80, "decision")
    xml += node("N9", "self.push(temp_stack.pop())", 200, 920, 200, 60, "process")
    xml += node("N10", "Повернення&lt;br&gt;max_val", 240, 1040, 120, 40, "end")
    
    # Edges
    xml += edge("E1", "N1", "N2")
    xml += edge("E2", "N2", "N3")
    xml += edge("E3", "N3", "N4", "ТАК", exitX=0.5, exitY=1, entryX=0.5, entryY=0)
    xml += edge("E4", "N3", "N8", "НІ", exitX=1, exitY=0.5, entryX=0.5, entryY=0, waypoints=[(460, 260), (460, 760), (300, 760)])
    xml += edge("E5", "N4", "N5")
    xml += edge("E6", "N5", "N6", "ТАК")
    xml += edge("E7", "N5", "N7", "НІ", exitX=1, exitY=0.5, entryX=0.5, entryY=0, waypoints=[(440, 480), (440, 640), (300, 640)])
    xml += edge("E8", "N6", "N7")
    # Back loop 1: N7 to N3
    xml += edge("E9", "N7", "N3", "", exitX=0, exitY=0.5, entryX=0, entryY=0.5, waypoints=[(120, 690), (120, 260)])
    
    xml += edge("E10", "N8", "N9", "ТАК")
    xml += edge("E11", "N8", "N10", "НІ", exitX=1, exitY=0.5, entryX=0.5, entryY=0, waypoints=[(460, 840), (460, 1010), (300, 1010)])
    # Back loop 2: N9 to N8
    xml += edge("E12", "N9", "N8", "", exitX=0, exitY=0.5, entryX=0, entryY=0.5, waypoints=[(120, 950), (120, 840)])

    xml += get_footer()
    with open(os.path.join(OUTDIR, "fc_stack_max.drawio"), "w", encoding="utf-8") as f:
        f.write(xml)

def create_queue_drawio():
    xml = get_header()
    
    # Nodes
    xml += node("Q1", "Початок&lt;br&gt;calculate_total_ram()", 190, 20, 220, 60, "start")
    xml += node("Q2", "total_ram = 0&lt;br&gt;size = self.count&lt;br&gt;i = 0", 200, 120, 200, 80, "process")
    xml += node("Q3", "i &lt; size?", 200, 240, 200, 80, "decision")
    xml += node("Q4", "pc_name, ram = dequeue()", 180, 360, 240, 60, "process")
    xml += node("Q5", "total_ram += ram", 220, 460, 160, 60, "process")
    xml += node("Q6", "enqueue(pc_name, ram)", 200, 560, 200, 60, "process")
    xml += node("Q7", "i += 1", 240, 660, 120, 60, "process")
    xml += node("Q8", "Повернення&lt;br&gt;total_ram", 240, 780, 120, 40, "end")
    
    # Edges
    xml += edge("EQ1", "Q1", "Q2")
    xml += edge("EQ2", "Q2", "Q3")
    xml += edge("EQ3", "Q3", "Q4", "ТАК", exitX=0.5, exitY=1, entryX=0.5, entryY=0)
    xml += edge("EQ4", "Q3", "Q8", "НІ", exitX=1, exitY=0.5, entryX=0.5, entryY=0, waypoints=[(460, 280), (460, 750), (300, 750)])
    xml += edge("EQ5", "Q4", "Q5")
    xml += edge("EQ6", "Q5", "Q6")
    xml += edge("EQ7", "Q6", "Q7")
    # Back loop: Q7 to Q3
    xml += edge("EQ8", "Q7", "Q3", "", exitX=0, exitY=0.5, entryX=0, entryY=0.5, waypoints=[(120, 690), (120, 280)])

    xml += get_footer()
    with open(os.path.join(OUTDIR, "fc_queue_ram.drawio"), "w", encoding="utf-8") as f:
        f.write(xml)

if __name__ == "__main__":
    create_stack_drawio()
    create_queue_drawio()
    print("Draw.io файли успішно згенеровано!")
