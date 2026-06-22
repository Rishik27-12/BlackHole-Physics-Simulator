import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge
from matplotlib.animation import FuncAnimation
import matplotlib.patches as patches

# Physical constants
G = 6.67430e-11          # Gravitational constant (m^3 kg^-1 s^-2)
c = 299792458            # Speed of light (m/s)
SOLAR_MASS = 1.989e30    # kg

def schwarzschild_radius(mass_solar):
    mass = mass_solar * SOLAR_MASS
    return (2 * G * mass) / (c ** 2)

def create_visualization(mass_solar):
    rs = schwarzschild_radius(mass_solar) / 1000  # convert to km
    photon_sphere = 1.5 * rs
    accretion_disk = 2.5 * rs
    limit = accretion_disk * 1.3

    fig, ax = plt.subplots(figsize=(12, 12))
    ax.set_facecolor("black")
    fig.patch.set_facecolor("black")
    
    # Initialize containers for animated objects
    animated_objects = {
        'disk_wedges': [],
        'horizon': None,
        'photon': None,
        'singularity': None,
        'disk': None
    }

    def init():
        return []

    def animate(frame):
        # Clear the axes completely for each frame
        ax.clear()
        
        # Animation progress (0 to 1)
        progress = min(frame / 60.0, 1.0)
        
        # Smooth easing function
        easing = 0.5 - 0.5 * np.cos(np.pi * progress)
        
        # Pre-calculate radii for labels
        horizon_radius = rs * easing
        photon_radius = photon_sphere * easing
        
        # Animated accretion disk (rotating wedges)
        if progress > 0.1:
            rotation_angle = (frame * 3) % 360  # Rotating disk
            num_segments = 8
            for i in range(num_segments):
                angle = (i * 360 / num_segments + rotation_angle) % 360
                wedge = Wedge(
                    (0, 0),
                    accretion_disk * easing,
                    angle,
                    angle + 45,
                    width=accretion_disk * 0.3 * easing,
                    color="orange",
                    alpha=0.2 + 0.1 * np.sin(frame * 0.1),
                    zorder=1
                )
                ax.add_patch(wedge)
        
        # Animated photon sphere (expanding with pulsing glow)
        if progress > 0.3:
            pulse = 0.9 + 0.1 * np.sin(frame * 0.15)
            
            # Create glowing effect with multiple circles
            glow = Circle(
                (0, 0),
                photon_radius * pulse * 1.05,
                fill=False,
                color="yellow",
                linewidth=1,
                alpha=0.3,
                linestyle=":",
                zorder=2
            )
            ax.add_patch(glow)
            
            photon = Circle(
                (0, 0),
                photon_radius,
                fill=False,
                color="yellow",
                linewidth=2.5,
                linestyle="--",
                zorder=2
            )
            ax.add_patch(photon)
        
        # Animated event horizon (expanding with glow effect)
        if progress > 0.5:
            # Glowing event horizon
            glow_horizon = Circle(
                (0, 0),
                horizon_radius * 1.1,
                color="red",
                alpha=0.15,
                zorder=3
            )
            ax.add_patch(glow_horizon)
            
            horizon = Circle(
                (0, 0),
                horizon_radius,
                color="red",
                alpha=0.8,
                zorder=3
            )
            ax.add_patch(horizon)
        
        # Animated singularity (appears last with pulsing effect)
        if progress > 0.7:
            singularity_radius = rs * 0.08 * easing
            pulse_singularity = 0.8 + 0.2 * np.sin(frame * 0.2)
            
            singularity = Circle(
                (0, 0),
                singularity_radius * pulse_singularity,
                color="white",
                zorder=4
            )
            ax.add_patch(singularity)
            
            # Singularity label
            ax.text(
                0, 0,
                "◉",
                color="white",
                fontsize=12,
                ha="center",
                va="center",
                zorder=5,
                alpha=min(1.0, progress * 2)
            )
        
        # Dynamic labels with fade-in effect
        alpha = min(1.0, progress)
        
        if progress > 0.5:
            ax.text(
                horizon_radius * 1.2, horizon_radius * 0.3,
                "Event Horizon",
                color="red", fontsize=11, alpha=alpha,
                bbox=dict(facecolor='black', alpha=0.5, pad=2)
            )
        
        if progress > 0.3:
            ax.text(
                photon_sphere * 1.1, photon_sphere * 0.2,
                "Photon Sphere",
                color="yellow", fontsize=11, alpha=alpha,
                bbox=dict(facecolor='black', alpha=0.5, pad=2)
            )
        
        if progress > 0.1:
            ax.text(
                accretion_disk * 0.6, -accretion_disk * 0.7,
                "Accretion Disk",
                color="orange", fontsize=11, alpha=alpha,
                bbox=dict(facecolor='black', alpha=0.5, pad=2)
            )
        
        # Info text with fade-in
        info = (
            f"Black Hole Mass: {mass_solar:.2f} Solar Masses\n"
            f"Schwarzschild Radius: {rs:.2f} km\n"
            f"Photon Sphere Radius: {photon_sphere:.2f} km"
        )
        
        ax.text(
            0.02, 0.98, info,
            transform=ax.transAxes,
            fontsize=10,
            color="white",
            verticalalignment="top",
            alpha=alpha,
            bbox=dict(facecolor="black", alpha=0.7)
        )
        
        # Set axis properties
        ax.set_xlim(-limit, limit)
        ax.set_ylim(-limit, limit)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        
        # Title
        ax.set_title(
            "Black Hole Event Horizon Visualizer",
            color="white",
            fontsize=16,
            pad=20
        )
        
        # Add grid background for scale
        ax.set_facecolor("black")
    
    # Create animation
    anim = FuncAnimation(
        fig, animate, init_func=init,
        frames=150,  # Total frames
        interval=50,  # milliseconds between frames
        blit=False,
        repeat=False
    )
    
    plt.show()

if __name__ == "__main__":
    print("=" * 60)
    print("BLACK HOLE EVENT HORIZON VISUALIZER")
    print("=" * 60)

    try:
        mass = float(input("Enter black hole mass (in Solar Masses): "))
        if mass <= 0:
            print("Mass must be positive.")
        else:
            create_visualization(mass)

    except ValueError:
        print("Please enter a valid number.")