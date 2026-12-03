
import React, { useState } from "react";

import velo from "./data/velo.json";
import chaussettes from "./data/chaussettes.json";

import { detectProduct } from "./services/productDetector";

import ProductHeader from "./components/ProductHeader";
import SockDescription from "./components/SockDescription";
import BikeDescription from "./components/BikeDescription";

import "./App.css";

function App() {
    const [product, setProduct] = useState(chaussettes);

    const productType = detectProduct(product);

    return (
        <>
            <nav className="navbar">
                <div className="logo">
                    DECATHLON<span>.</span>
                </div>

                <div className="nav-label">
                    SMART DESCRIPTION
                </div>
            </nav>

            <main className="container">

                <section className="intro">
                    <h1>Le sport, à votre façon.</h1>

                    <p>
                        Découvrez une expérience produit intelligente,
                        adaptée à vos besoins et à votre pratique sportive.
                    </p>
                </section>

                <section aria-label="Choisir un produit">
                    <h2>Découvrez nos produits</h2>

                    <div className="product-switch">
                        <button
                            className={`switch-button ${productType === "socks" ? "active" : ""
                                }`}
                            onClick={() => setProduct(chaussettes)}
                            aria-pressed={productType === "socks"}
                        >
                            Chaussettes
                        </button>

                        <button
                            className={`switch-button ${productType === "bike" ? "active" : ""
                                }`}
                            onClick={() => setProduct(velo)}
                            aria-pressed={productType === "bike"}
                        >
                            Vélo Gravel
                        </button>
                    </div>
                </section>

                <section className="product-card">
                    <ProductHeader product={product} />

                    {productType === "socks" && (
                        <SockDescription product={product} />
                    )}

                    {productType === "bike" && (
                        <BikeDescription product={product} />
                    )}

                    {productType === "generic" && (
                        <p>Ce produit n'est pas encore reconnu.</p>
                    )}
                </section>

            </main>

            <footer className="footer">
                DECATHLON SMART DESCRIPTION — Projet Nuit de l'Info
            </footer>
        </>
    );
}

export default App;
