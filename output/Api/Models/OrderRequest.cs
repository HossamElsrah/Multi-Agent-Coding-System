using Core.Entities;

namespace Api.Models
{
    /// <summary>
    /// DTO used by the API to request an order placement.
    /// </summary>
    public sealed class OrderRequest
    {
        /// <summary>
        /// Gets or sets the product identifier to order.
        /// </summary>
        public int ProductId { get; set; }

        /// <summary>
        /// Gets or sets the quantity to order.
        /// </summary>
        public int Qty { get; set; }

        /// <summary>
        /// Gets or sets the type of customer for discount determination.
        /// </summary>
        public CustomerType CustomerType { get; set; } = CustomerType.Regular;

        /// <summary>
        /// Gets or sets a value indicating whether seasonal discount should be applied.
        /// </summary>
        public bool IsSeasonal { get; set; }
    }
}