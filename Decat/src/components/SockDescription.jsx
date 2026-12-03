
import React from "react";
import ProductImage from "./ProductImage";

function SockDescription({ product }) {
    const features = product.functionalities || [];
    const composition = product.models?.[0]?.composition;

    return (
        <div>
            <ProductImage
                src="/images/chaussettes.jpg"
                alt="Chaussettes de sport"
            />

            <h2>Le confort à chaque mouvement</h2>

            <div className="feature-grid">
                {features.map((feature, index) => (
                    <article className="feature-card" key={index}>
                        <h3>{feature.functionalityTitle}</h3>
                        <p>{feature.functionalityValue}</p>
                    </article>
                ))}
            </div>

            {composition && (
                <section className="info-section">
                    <h3>Composition</h3>
                    <p>{composition}</p>
                </section>
            )}

            {product.maintenanceAdv && (
                <section className="info-section">
                    <h3>Conseils d'entretien</h3>
                    <p>{product.maintenanceAdv}</p>
                </section>
            )}
        </div>
    );
}

export default SockDescription;
