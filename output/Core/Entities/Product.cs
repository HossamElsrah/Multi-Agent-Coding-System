namespace Core.Entities
{
    /// <summary>
    /// Represents a product in the e-commerce catalog.
    /// </summary>
    public class Product : IEntity
    {
        /// <summary>
        /// Gets or sets the unique identifier for the product.
        /// </summary>
        public int Id { get; set; }

        /// <summary>
        /// Gets or sets the name of the product.
        /// </summary>
        public string Name { get; set; } = string.Empty;

        /// <summary>
        /// Gets or sets the price of the product.
        /// </summary>
        public decimal Price { get; set; }

        /// <summary>
        /// Gets or sets the description of the product.
        /// </summary>
        public string Description { get; set; } = string.Empty;

        /// <summary>
        /// Gets or sets the available stock quantity for the product.
        /// </summary>
        public int Stock { get; set; }

        /// <summary>
        /// Gets or sets the total number of times this product has been purchased.
        /// </summary>
        public int PurchaseCount { get; set; }
    }
}