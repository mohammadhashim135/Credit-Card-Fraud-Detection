import plotly.express as px
import plotly.graph_objects as go


BG_COLOR = "#070B14"
CARD_COLOR = "#111827"
GRID_COLOR = "rgba(168,85,247,0.12)"
FONT_FAMILY = "Inter"

PURPLE_1 = "#A855F7"
PURPLE_2 = "#C084FC"
PURPLE_3 = "#7C3AED"
PINK = "#EC4899"


def fraud_pie_chart(df):

    class_counts = df["Class"].value_counts()

    labels = ["Valid", "Fraud"]

    values = [
        class_counts[0],
        class_counts[1]
    ]

    fig = go.Figure(
        data=[
            go.Pie(
                labels=labels,
                values=values,
                hole=0.6,
                pull=[0, 0.14],
                textinfo="label+percent",
                textfont=dict(
                    size=17,
                    color="white"
                ),
                marker=dict(
                    colors=[
                        PURPLE_2,
                        PINK
                    ],
                    line=dict(
                        color=BG_COLOR,
                        width=5
                    )
                ),
                rotation=40
            )
        ]
    )

    fig.update_layout(
        title=dict(
            text="💳 Fraud vs Genuine Transactions",
            x=0.5,
            font=dict(
                size=28,
                color="white"
            )
        ),
        paper_bgcolor=BG_COLOR,
        plot_bgcolor=BG_COLOR,
        font=dict(
            family=FONT_FAMILY,
            color="white"
        ),
        legend=dict(
            orientation="h",
            y=-0.12,
            x=0.5,
            xanchor="center"
        ),
        height=600,
        margin=dict(
            t=90,
            b=60,
            l=20,
            r=20
        )
    )

    return fig


def amount_histogram(df):

    fig = px.histogram(
        df,
        x="Amount",
        nbins=120,
        opacity=0.95
    )

    fig.update_traces(
        marker=dict(
            color=PURPLE_1,
            line=dict(
                color=PURPLE_2,
                width=1
            )
        ),
        hovertemplate=
        "<b>Amount:</b> %{x}<br>" +
        "<b>Transactions:</b> %{y}<extra></extra>"
    )

    fig.update_layout(
        title=dict(
            text="💰 Transaction Amount Distribution",
            x=0.5,
            font=dict(
                size=28,
                color="white"
            )
        ),
        xaxis=dict(
            title="Transaction Amount",
            showgrid=True,
            gridcolor=GRID_COLOR,
            zeroline=False
        ),
        yaxis=dict(
            title="Count",
            showgrid=True,
            gridcolor=GRID_COLOR,
            zeroline=False
        ),
        paper_bgcolor=BG_COLOR,
        plot_bgcolor=CARD_COLOR,
        font=dict(
            family=FONT_FAMILY,
            color="white",
            size=15
        ),
        bargap=0.02,
        height=600,
        margin=dict(
            t=90,
            b=60,
            l=60,
            r=30
        )
    )

    return fig


def fraud_amount_scatter(df):

    sample_df = df.sample(
        6000,
        random_state=42
    )

    fig = px.scatter(
        sample_df,
        x="Time",
        y="Amount",
        color="Class",
        opacity=0.8,
        color_discrete_map={
            0: PURPLE_2,
            1: PINK
        }
    )

    fig.update_traces(
        marker=dict(
            size=8,
            line=dict(
                color="rgba(255,255,255,0.15)",
                width=1
            )
        ),
        hovertemplate=
        "<b>Time:</b> %{x}<br>" +
        "<b>Amount:</b> %{y}<extra></extra>"
    )

    fig.update_layout(
        title=dict(
            text="🚨 Fraud Detection Pattern Analysis",
            x=0.5,
            font=dict(
                size=28,
                color="white"
            )
        ),
        xaxis=dict(
            title="Transaction Time",
            showgrid=True,
            gridcolor=GRID_COLOR,
            zeroline=False
        ),
        yaxis=dict(
            title="Transaction Amount",
            showgrid=True,
            gridcolor=GRID_COLOR,
            zeroline=False
        ),
        paper_bgcolor=BG_COLOR,
        plot_bgcolor=CARD_COLOR,
        font=dict(
            family=FONT_FAMILY,
            color="white",
            size=15
        ),
        legend=dict(
            orientation="h",
            y=1.03,
            x=1,
            xanchor="right"
        ),
        height=650,
        margin=dict(
            t=90,
            b=60,
            l=60,
            r=30
        )
    )

    return fig