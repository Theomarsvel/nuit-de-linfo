
import React, { useState } from "react";

const sizeRanges = [
    { size: "XS", min: 154, max: 165 },
    { size: "S", min: 165, max: 173 },
    { size: "M", min: 173, max: 180 },
    { size: "L", min: 180, max: 188 },
    { size: "XL", min: 188, max: 200 }
];

function SizeGuide() {
    const [height, setHeight] = useState("");
    const [recommendation, setRecommendation] = useState(null);

    function findSize() {
        const value = Number(height);

        if (!height || value < 100 || value > 230) {
            setRecommendation("invalid");
            return;
        }

        const result = sizeRanges.find(
            item => value >= item.min && value < item.max
        );

        setRecommendation(result ? result.size : "outside");
    }

    return (
        <section className="info-section">
            <h3>Quel vélo choisir selon votre taille ?</h3>

            <p>
                Indiquez votre taille pour obtenir une première
                recommandation de taille de cadre.
            </p>

            <label htmlFor="height">Votre taille en centimètres</label>

            <div className="size-form">
                <input
                    id="height"
                    type="number"
                    min="100"
                    max="230"
                    placeholder="Exemple : 175"
                    value={height}
                    onChange={event => {
                        setHeight(event.target.value);
                        setRecommendation(null);
                    }}
                />

                <button onClick={findSize}>
                    Trouver ma taille
                </button>
            </div>

            {recommendation === "invalid" && (
                <p role="alert">
                    Merci de saisir une taille valide.
                </p>
            )}

            {recommendation === "outside" && (
                <p role="status">
                    Votre taille est en dehors des plages indiquées.
                    Demandez conseil à un spécialiste Decathlon.
                </p>
            )}

            {recommendation && sizeRanges.some(
                item => item.size === recommendation
            ) && (
                    <div className="size-result" role="status">
                        <strong>Notre suggestion : taille {recommendation}</strong>
                        <p>
                            Essayez cette taille et confirmez votre choix
                            avec un spécialiste ou un essai du vélo.
                        </p>
                    </div>
                )}

            <p className="size-note">
                Guide indicatif : la morphologie et la longueur
                d'entrejambe peuvent également influencer le choix.
            </p>
        </section>
    );
}

export default SizeGuide;
