from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def main_page():
    html_content = """
    <html>
    <head>
        <title>ElectroPrime - Luxury Electronics</title>
        <style>
            * { margin:0; padding:0; box-sizing:border-box; font-family:'Poppins', sans-serif; }
            body { background:#0f0f1f; color:#eee; line-height:1.6; }

            /* Header */
            header { display:flex; justify-content:space-between; align-items:center; padding:20px 60px; background:linear-gradient(90deg,#1a1a2e,#0f0f1f); }
            header h1 { font-size:32px; font-weight:700; color:#fff; }
            nav a { margin-left:30px; font-weight:600; color:#ccc; transition:0.3s; }
            nav a:hover { color:#ff6b6b; }

            /* Hero */
            .hero { display:flex; flex-direction:column; align-items:center; justify-content:center; height:80vh; background:linear-gradient(180deg, #1a1a2e 0%, #0f0f1f 100%); text-align:center; padding:0 20px; }
            .hero h2 { font-size:60px; font-weight:800; margin-bottom:20px; color:#ff6b6b; }
            .hero p { font-size:24px; margin-bottom:30px; color:#ccc; }
            .hero button { background:#ff6b6b; color:white; border:none; padding:20px 50px; font-size:20px; border-radius:12px; cursor:pointer; transition:0.3s; }
            .hero button:hover { background:#ff4b4b; transform:scale(1.05); }

            /* Features */
            .features { display:flex; flex-wrap:wrap; justify-content:space-around; max-width:1200px; margin:60px auto; gap:30px; }
            .feature-card { background:#1b1b2f; border-radius:15px; padding:35px 25px; flex:1 1 250px; text-align:center; box-shadow:0 10px 25px rgba(0,0,0,0.2); transition:0.3s; }
            .feature-card:hover { transform:translateY(-5px); box-shadow:0 15px 35px rgba(0,0,0,0.3); }
            .feature-card h3 { font-size:22px; color:#ff6b6b; margin-bottom:15px; }
            .feature-card p { color:#ddd; font-size:16px; }

            /* Products */
            .products { max-width:1300px; margin:80px auto; padding:0 20px; }
            .products h2 { font-size:40px; text-align:center; margin-bottom:50px; color:#ff6b6b; }
            .product-grid { display:flex; flex-wrap:wrap; justify-content:center; gap:35px; }
            .product-card { background:#1b1b2f; border-radius:15px; width:260px; overflow:hidden; text-align:center; box-shadow:0 12px 35px rgba(0,0,0,0.3); transition:0.3s; }
            .product-card:hover { transform:translateY(-8px); box-shadow:0 18px 40px rgba(0,0,0,0.4); }
            .product-card img { width:100%; height:200px; object-fit:cover; }
            .product-card h4 { font-size:20px; margin:15px 0 5px 0; color:#ff6b6b; }
            .product-card p { font-size:15px; color:#ccc; margin-bottom:10px; }
            .product-card span { font-weight:700; font-size:18px; color:#fff; display:block; margin-bottom:15px; }

            /* Testimonials */
            .testimonials { background:#0f0f1f; padding:60px 20px; text-align:center; }
            .testimonials h2 { font-size:36px; margin-bottom:50px; color:#ff6b6b; }
            .testimonial-card { background:#1b1b2f; border-radius:12px; padding:25px; margin:15px; display:inline-block; width:260px; color:#ccc; box-shadow:0 8px 25px rgba(0,0,0,0.3); }
            .testimonial-card p { font-style:italic; margin-bottom:15px; }
            .testimonial-card span { font-weight:700; color:#ff6b6b; }

            /* Footer */
            footer { background:#0d0f17; color:#aaa; text-align:center; padding:30px; margin-top:60px; font-size:14px; }
        </style>
    </head>
    <body>
        <!-- Header -->
        <header>
            <h1>ElectroPrime</h1>
            <nav>
                <a href="/">Home</a>
                <a href="#">Products</a>
                <a href="#">Categories</a>
                <a href="#">Contact</a>
            </nav>
        </header>

        <!-- Hero -->
        <section class="hero">
            <h2>ElectroPrime</h2>
            <p>Luxury Electronics • Phones • TVs • Home Appliances</p>
            <button>Shop Now</button>
        </section>

        <!-- Features -->
        <section class="features">
            <div class="feature-card">
                <h3>Cutting-Edge Technology</h3>
                <p>Experience the latest in electronics with unmatched quality.</p>
            </div>
            <div class="feature-card">
                <h3>Premium Quality</h3>
                <p>All products carefully curated to meet the highest standards.</p>
            </div>
            <div class="feature-card">
                <h3>Secure & Fast</h3>
                <p>Reliable shopping experience with fast checkout and secure payments.</p>
            </div>
        </section>

        <!-- Products -->
        <section class="products">
            <h2>Featured Products</h2>
            <div class="product-grid">
                <div class="product-card">
                    <img src="https://via.placeholder.com/260x200?text=Smartphone+X1" alt="Smartphone X1">
                    <h4>Smartphone X1</h4>
                    <p>Category: Phone</p>
                    <span>$899</span>
                </div>
                <div class="product-card">
                    <img src="https://via.placeholder.com/260x200?text=OLED+TV+55" alt="OLED TV 55">
                    <h4>OLED TV 55"</h4>
                    <p>Category: TV</p>
                    <span>$1,299</span>
                </div>
                <div class="product-card">
                    <img src="https://via.placeholder.com/260x200?text=Microwave+Pro" alt="Microwave Pro">
                    <h4>Microwave Pro</h4>
                    <p>Category: Home Appliance</p>
                    <span>$349</span>
                </div>
                <div class="product-card">
                    <img src="https://via.placeholder.com/260x200?text=Electric+Oven+360" alt="Electric Oven 360">
                    <h4>Electric Oven 360</h4>
                    <p>Category: Home Appliance</p>
                    <span>$599</span>
                </div>
            </div>
        </section>

        <!-- Testimonials -->
        <section class="testimonials">
            <h2>What Our Customers Say</h2>
            <div class="testimonial-card">
                <p>"Best electronics store I’ve ever shopped at. Quality is unmatched!"</p>
                <span>- Alex P.</span>
            </div>
            <div class="testimonial-card">
                <p>"Fast delivery and amazing products. Highly recommended."</p>
                <span>- Sophia L.</span>
            </div>
            <div class="testimonial-card">
                <p>"Professional, sleek, and premium feel. Worth every penny!"</p>
                <span>- Mark D.</span>
            </div>
        </section>

        <!-- Footer -->
        <footer>
            &copy; 2026 ElectroPrime. All rights reserved.
        </footer>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
