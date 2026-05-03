using Microsoft.AspNetCore.Mvc;
using Core.Discounts;
using Core.Entities;
using Core.Services;

namespace Api.Controllers
{
    /// <summary>
    /// API controller for product operations.
    /// </summary>
    [ApiController]
    [Route("[controller]")]
    public sealed class ProductController : ControllerBase
    {
        private readonly ProductService _productService;

        /// <summary>
        /// Initializes a new instance of the <see cref="ProductController"/> class.
        /// </summary>
        /// <param name="productService">The product service for business logic.</param>
        public ProductController(ProductService productService)
        {
            _productService = productService;
        }

        /// <summary>
        /// Places an order for a product.
        /// </summary>
        /// <param name="request">The order request containing product ID and quantity.</param>
        /// <returns>The result of the order placement.</returns>
        [HttpPost("order")]
        public IActionResult PlaceOrder([FromBody] OrderRequest request)
        {
            var result = _productService.PlaceOrder(
                request.ProductId, 
                request.Qty,
                request.CustomerType,
                request.IsSeasonal);

            return Ok(result);
        }
    }
}