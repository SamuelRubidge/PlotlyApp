from flask import Flask
import plotly.graph_objects as go
import numpy as np

app = Flask(__name__)

@app.route('/')
def home():
    r12 = np.linspace(-0.99, 0.99, 100)
    r23 = np.linspace(-0.99, 0.99, 100)
    R12, R23 = np.meshgrid(r12, r23)
    min_R13 = (R12 * R23) - np.sqrt((1 - R12**2) * (1 - R23**2))

    fig = go.Figure(data=[go.Surface(z=min_R13, x=r12, y=r23, colorscale='RdBu', showscale=True)])

    fig.add_trace(go.Scatter3d(
        x=[-0.5], y=[-0.5], z=[-0.5],
        mode='markers',
        marker=dict(size=8, color='lime', line=dict(color='black', width=2)),
        name='Uniform Min'
    ))

    fig.update_layout(
        title='Interactive: Minimum Correlation of Variables A & C',
        scene=dict(
            xaxis_title='Correlation A & B (R12)',
            yaxis_title='Correlation B & C (R23)',
            zaxis_title='Min Correlation (R13)',
            xaxis=dict(range=[-1, 1]),
            yaxis=dict(range=[-1, 1]),
            zaxis=dict(range=[-1, 1])
        ),
        width=800, height=800
    )

    return fig.to_html(full_html=True)
