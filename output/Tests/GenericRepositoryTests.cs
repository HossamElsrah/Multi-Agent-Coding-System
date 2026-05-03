using Core.Entities;
using Core.Repositories;
using NUnit.Framework;

namespace Tests
{
    [TestFixture]
    public class GenericRepositoryTests
    {
        private GenericRepository<Product> _repository;

        [SetUp]
        public void Setup()
        {
            _repository = new GenericRepository<Product>();
        }

        [Test]
        public void Add_Entity_ReturnsTrue()
        {
            var product = new Product { Id = 1, Name = "Test" };
            var result = _repository.Add(product);
            Assert.IsTrue(result);
            Assert.IsNotNull(_repository.GetById(1));
        }

        [Test]
        public void Add_NullEntity_ReturnsFalse()
        {
            var result = _repository.Add(null);
            Assert.IsFalse(result);
        }

        [Test]
        public void GetById_ExistingId_ReturnsEntity()
        {
            var product = new Product { Id = 1, Name = "Test" };
            _repository.Add(product);
            var result = _repository.GetById(1);
            Assert.AreEqual(product, result);
        }

        [Test]
        public void GetById_NonExistingId_ReturnsNull()
        {
            var result = _repository.GetById(999);
            Assert.IsNull(result);
        }

        [Test]
        public void GetAll_WithEntities_ReturnsAll()
        {
            _repository.Add(new Product { Id = 1, Name = "P1" });
            _repository.Add(new Product { Id = 2, Name = "P2" });
            var result = _repository.GetAll();
            Assert.AreEqual(2, result.Count);
        }

        [Test]
        public void Remove_ExistingEntity_ReturnsTrue()
        {
            var product = new Product { Id = 1, Name = "Test" };
            _repository.Add(product);
            var result = _repository.Remove(product);
            Assert.IsTrue(result);
            Assert.IsNull(_repository.GetById(1));
        }

        [Test]
        public void Update_ExistingEntity_UpdatesValues()
        {
            var product = new Product { Id = 1, Name = "Test", Price = 10m };
            _repository.Add(product);
            product.Price = 20m;
            _repository.Update(product);
            var updated = _repository.GetById(1);
            Assert.AreEqual(20m, updated.Price);
        }
    }
}