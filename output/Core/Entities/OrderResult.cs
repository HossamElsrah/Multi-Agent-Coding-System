namespace Core.Entities
{
    /// <summary>
    /// Represents the result of an order placement operation.
    /// </summary>
    public class OrderResult
    {
        /// <summary>
        /// Gets or sets a value indicating whether the order was successful.
        /// </summary>
        public bool Success { get; set; }

        /// <summary>
        /// Gets or sets the final price after discount applied.
        /// </summary>
        public decimal FinalPrice { get; set; }

        /// <summary>
        /// Gets or sets the discount type that was applied.
        /// </summary>
        public string DiscountType { get; set; } = string.Empty;
    }
}