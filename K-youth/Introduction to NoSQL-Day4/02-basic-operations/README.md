# Basic MongoDB Operations (CRUD)

## 📖 Overview

This section covers the fundamental CRUD operations in MongoDB:

- **Create**: Insert documents
- **Read**: Query documents
- **Update**: Modify documents
- **Delete**: Remove documents

## 📁 Files in this section

- `crud_operations.py` - Complete CRUD examples
- `insert_examples.py` - Document insertion examples
- `query_examples.py` - Document querying examples
- `update_examples.py` - Document update examples
- `delete_examples.py` - Document deletion examples

## 🎯 Learning Objectives

After completing this section, you will understand:

- How to connect to MongoDB using PyMongo
- How to insert single and multiple documents
- How to query documents with various filters
- How to update documents using different operators
- How to delete documents safely

## 🚀 Run the Examples

```bash
# Run complete CRUD operations
python crud_operations.py

# Run individual operation examples
python insert_examples.py
python query_examples.py
python update_examples.py
python delete_examples.py
```

## 📋 Key Concepts

### Document Structure

```python
{
    "_id": ObjectId("..."),
    "name": "John Doe",
    "age": 30,
    "email": "john@example.com",
    "skills": ["Python", "MongoDB"],
    "address": {
        "city": "New York",
        "country": "USA"
    }
}
```

### Common Operations

- `insert_one()` - Insert single document
- `insert_many()` - Insert multiple documents
- `find()` - Query multiple documents
- `find_one()` - Query single document
- `update_one()` - Update single document
- `update_many()` - Update multiple documents
- `delete_one()` - Delete single document
- `delete_many()` - Delete multiple documents

## 🔗 Next Steps

After mastering basic operations, proceed to `03-data-modeling/` to learn about document design patterns.
