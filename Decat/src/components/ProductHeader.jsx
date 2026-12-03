
import React from "react";

function ProductHeader({ product }) {
    const nature = product.commercialProductNature?.label;

    const description = product.description
        ?.replace(/<[^>]*>/g, "")
        .trim();

    const title =
        nature === "chaussettes"
            ? "Vos chaussettes de sport"
            : nature === "gravel"
                ? "Votre vélo Gravel"
                : "Découvrez notre produit";

    return (
        <header>
            <span className="product-tag">
                {nature || "Produit Decathlon"}
            </span>

            <h2 className="product-title">
                {title}
            </h2>

            <p className="product-description">
                {description}
            </p>
        </header>
    );
}

export default ProductHeader;
