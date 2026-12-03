
import React from "react";
import ProductImage from "./ProductImage";
import SizeGuide from "./SizeGuide";

function BikeDescription({ product }) {
    const features = product.functionalities || [];

    return (
        <div>
            <ProductImage
                src="/images/velo-gravel.jpg"
                alt="Vélo Gravel"
            />

            <h2>Partez à l'aventure avec votre Gravel</h2>

            <div className="feature-grid">
                {features.map((feature, index) => (
                    <article className="feature-card" key={index}>
                        <h3>{feature.functionalityTitle}</h3>
                        <p>{feature.functionalityValue}</p>
                    </article>
                ))}
            </div>

            <SizeGuide />

            {product.maintenanceAdv && (
                <section className="info-section">
                    <h3>Entretien de votre vélo</h3>
                    <p>{product.maintenanceAdv}</p>
                </section>
            )}
        </div>
    );
}

export default BikeDescription;
