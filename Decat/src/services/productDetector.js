
export function detectProduct(product) {
  const nature = product?.commercialProductNature?.label;

  if (nature === "chaussettes") {
    return "socks";
  }

  if (nature === "gravel") {
    return "bike";
  }

  return "generic";
}
