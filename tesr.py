import matplotlib.pyplot as plt
import matplotlib.patches as patches

def create_wishlist_compare_images():
    # --- Shared Layout Helper (Product Page) ---
    def draw_product_page(ax, highlight_target):
        # Background
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 60)
        ax.axis('off')
        ax.add_patch(patches.Rectangle((0, 0), 100, 60, color='#fff5f2')) # Pinkish bg from screenshot

        # Header (Partial)
        ax.add_patch(patches.Rectangle((0, 52), 100, 8, color='white'))
        ax.text(5, 55, "Fulfil", fontsize=15, fontname='serif')
        
        # Product Image (Left)
        ax.add_patch(patches.Rectangle((10, 10), 35, 35, color='gray', alpha=0.3)) # Placeholder
        ax.text(27.5, 27.5, "Ảnh Giường", ha='center', color='white')

        # Product Info (Right)
        ax.text(50, 40, "Giường gỗ 2 tầng cho bé\nthiết kế linh hoạt Soraya", fontsize=12, fontweight='bold')
        ax.text(50, 35, "***** 4.0 | 1 bài đánh giá", fontsize=8, color='gray')
        ax.text(50, 30, "11.530.000₫", fontsize=12, color='black')
        
        # Buttons Area
        # Wishlist Button
        ax.add_patch(patches.Rectangle((50, 44), 15, 4, edgecolor='blue', facecolor='none', linestyle='-'))
        ax.text(52, 45, "♡ Yêu thích", fontsize=8, color='blue')

        # Compare Button (Toggle)
        ax.add_patch(patches.Rectangle((68, 44), 18, 4, edgecolor='green', facecolor='#eee'))
        ax.text(70, 45, "So sánh", fontsize=8, color='green')
        # Toggle circle
        ax.add_patch(patches.Circle((83, 46), 1.5, color='green'))

        # Add to cart buttons (Bottom)
        ax.add_patch(patches.Rectangle((50, 15), 30, 5, color='#c9302c')) # Red button
        ax.text(65, 17.5, "Thêm vào giỏ hàng", color='white', ha='center', fontsize=8)

        # HIGHLIGHT LOGIC
        if highlight_target == 'wishlist':
            # Highlight Wishlist
            rect = patches.Rectangle((49, 43), 17, 6, linewidth=2, edgecolor='red', facecolor='none')
            ax.add_patch(rect)
            ax.annotate("Nhấn vào đây", xy=(57, 43), xytext=(57, 38),
                        arrowprops=dict(facecolor='red', shrink=0.05), color='red', fontsize=10, fontweight='bold', ha='center')
        
        elif highlight_target == 'compare_add':
            # Highlight Compare Toggle
            rect = patches.Rectangle((67, 43), 20, 6, linewidth=2, edgecolor='red', facecolor='none')
            ax.add_patch(rect)
            ax.annotate("Bật nút So sánh", xy=(77, 49), xytext=(77, 55),
                        arrowprops=dict(facecolor='red', shrink=0.05), color='red', fontsize=10, fontweight='bold', ha='center')

    # --- Image 1: Wishlist Action ---
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    draw_product_page(ax1, 'wishlist')
    plt.tight_layout()
    plt.savefig("wishlist_step.png")
    plt.close()

    # --- Image 2: Compare Add Action ---
    fig2, ax2 = plt.subplots(figsize=(10, 6))
    draw_product_page(ax2, 'compare_add')
    plt.tight_layout()
    plt.savefig("compare_step1.png")
    plt.close()

    # --- Image 3: Compare View Menu ---
    fig3, ax3 = plt.subplots(figsize=(10, 2))
    ax3.set_xlim(0, 100)
    ax3.set_ylim(0, 20)
    ax3.axis('off')
    ax3.add_patch(patches.Rectangle((0, 0), 100, 20, color='#f9f5f0')) # Header bg

    # Menu Items
    menu_items = ["So sánh", "Tất cả sản phẩm", "Phòng ăn", "Phòng ngủ", "Phòng làm việc"]
    
    # Draw Menu
    start_x = 5
    for item in menu_items:
        if item == "So sánh":
            ax3.text(start_x, 10, item, fontsize=10, color='black', fontweight='bold')
            # Highlight
            rect = patches.Rectangle((start_x - 1, 6), 12, 10, linewidth=2, edgecolor='red', facecolor='none')
            ax3.add_patch(rect)
            ax3.annotate("Nhấn vào đây để xem", xy=(start_x + 6, 6), xytext=(start_x + 20, 2),
                        arrowprops=dict(facecolor='red', shrink=0.05), color='red', fontsize=9)
        else:
            ax3.text(start_x, 10, item, fontsize=9, color='gray')
        start_x += 18

    plt.tight_layout()
    plt.savefig("compare_step2.png")
    plt.close()

create_wishlist_compare_images()