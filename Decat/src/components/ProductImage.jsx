
import React from "react";

function ProductImage({ alt, src }) {
    return (
        <div className="product-image-container">
            <img
                className="product-image"
                src={src}
                alt={alt}
            />
        </div>
    );
}

export default ProductImage;
