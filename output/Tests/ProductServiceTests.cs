using System;
using Core.Discounts;
using Core.Entities;
using Core.Exceptions;
using Core.Repositories;
using Core.Services;
using Moq;
using NUnit.Framework;

namespace Tests
{
    [TestFixture]
    public class ProductServiceTests
    {
        private ProductRepository _repository;
        private IDiscountStrategyFactory _discountFactory;
        private ProductService _productService;
        private Product _testProduct;

        [SetUp]
        public void Setup()
        {
            _repository = new ProductRepository();
            _discountFactory = new DiscountStrategyFactory();
            _productService = new ProductService(_repository, _discountFactory);
            _testProduct = new Product 
            { 
                Id = 1, 
                Name = "Test Product", 
                Price = 100m, 
                Stock = 10, 
                PurchaseCount = 0 
            };
            _repository.Add(_testProduct);
        }

        [Test]
        public void PlaceOrder_WithValidProductAndStock_ReturnsSuccess()
        {
            var result = _productService.PlaceOrder(1, 2);

            Assert.IsTrue(result.Success);
            Assert.AreEqual(8, _testProduct.Stock);
            Assert.AreEqual(2, _testProduct.PurchaseCount);
            Assert.AreEqual(200m, result.FinalPrice);
        }

        [Test]
        public void PlaceOrder_WithZeroQuantity_ThrowsArgumentOutOfRangeException()
        {
            var ex = Assert.Throws<ArgumentOutOfRangeException>(() => _productService.PlaceOrder(1, 0));
            Assert.That(ex.ParamName, Is.EqualTo("quantity"));
        }

        [Test]
        public void PlaceOrder_WithNegativeQuantity_ThrowsArgumentOutOfRangeException()
        {
            Assert.Throws<ArgumentOutOfRangeException>(() => _productService.PlaceOrder(1, -1));
        }

        [Test]
        public void PlaceOrder_WithInsufficientStock_ThrowsInsufficientStockException()
        {
            var ex = Assert.Throws<InsufficientStockException>(() => _productService.PlaceOrder(1, 100));
            Assert.That(ex.Message, Does.Contain("Insufficient stock"));
        }

        [Test]
        public void PlaceOrder_WithNonExistingProduct_ThrowsProductNotFoundException()
        {
            var ex = Assert.Throws<ProductNotFoundException>(() => _productService.PlaceOrder(999, 1));
            Assert.That(ex.Message, Does.Contain("not found"));
        }

        [Test]
        public void PlaceOrder_WithOutOfStockProduct_ThrowsProductOutOfStockException()
        {
            _testProduct.Stock = 0;
            var ex = Assert.Throws<ProductOutOfStockException>(() => _productService.PlaceOrder(1, 1));
            Assert.That(ex.Message, Does.Contain("out of stock"));
        }

        [Test]
        public void PlaceOrder_WithSeasonalDiscount_AppliesDiscount()
        {
            var result = _productService.PlaceOrder(1, 2, CustomerType.Regular, true);

            Assert.AreEqual(90m, result.FinalPrice);
            Assert.AreEqual("Seasonal", result.DiscountType);
        }

        [Test]
        public void PlaceOrder_WithVIPDiscount_AppliesDiscount()
        {
            var result = _productService.PlaceOrder(1, 2, CustomerType.VIP, false);

            Assert.AreEqual(85m, result.FinalPrice);
            Assert.AreEqual("VIP", result.DiscountType);
        }

        [Test]
        public void PlaceOrder_WithVIPAndSeasonal_AppliesSeasonalDiscount()
        {
            var result = _productService.PlaceOrder(1, 2, CustomerType.VIP, true);

            Assert.AreEqual(90m, result.FinalPrice);
            Assert.AreEqual("Seasonal", result.DiscountType);
        }

        [Test]
        public void GetDiscountedPrice_WithVIPDiscount_ReturnsDiscountedPrice()
        {
            var price = _productService.GetDiscountedPrice(_testProduct, 100m, CustomerType.VIP, false);
            Assert.AreEqual(85m, price);
        }
    }
}