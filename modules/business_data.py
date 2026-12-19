
# ==========================================================
# TECHZONE ELECTRONICS
# Fictional demonstration product catalogue
# All prices and stock figures are sample data in PKR.
# ==========================================================

PRODUCTS = [

    # ---------------- LAPTOPS ----------------

    {
        "sku": "TZ-LAP-001",
        "name": "Lenovo ThinkPad E14 Gen 5",
        "category": "Laptop",
        "price_pkr": 185000,
        "cpu": "Intel Core i5-1335U",
        "ram_gb": 16,
        "storage": "512 GB SSD",
        "display": "14-inch FHD",
        "warranty": "1 year",
        "stock_demo": 8,
        "use": ["Office work", "Programming", "General business", "Study"]
    },
    {
        "sku": "TZ-LAP-002",
        "name": "HP 15s",
        "category": "Laptop",
        "price_pkr": 145000,
        "cpu": "Intel Core i5-1235U",
        "ram_gb": 8,
        "storage": "512 GB SSD",
        "display": "15.6-inch FHD",
        "warranty": "1 year",
        "stock_demo": 6,
        "use": ["Office work", "Study", "Home use", "General business"]
    },
    {
        "sku": "TZ-LAP-003",
        "name": "Dell Inspiron 15 3530",
        "category": "Laptop",
        "price_pkr": 165000,
        "cpu": "Intel Core i5-1334U",
        "ram_gb": 16,
        "storage": "512 GB SSD",
        "display": "15.6-inch FHD",
        "warranty": "1 year",
        "stock_demo": 5,
        "use": ["Office work", "Programming", "General business", "Study"]
    },
    {
        "sku": "TZ-LAP-004",
        "name": "Acer Aspire 5",
        "category": "Laptop",
        "price_pkr": 155000,
        "cpu": "Intel Core i5-1235U",
        "ram_gb": 8,
        "storage": "512 GB SSD",
        "display": "15.6-inch FHD",
        "warranty": "1 year",
        "stock_demo": 4,
        "use": ["Office work", "Study", "Home use"]
    },
    {
        "sku": "TZ-LAP-005",
        "name": "ASUS VivoBook 15",
        "category": "Laptop",
        "price_pkr": 158000,
        "cpu": "Intel Core i5 processor",
        "ram_gb": 8,
        "storage": "512 GB SSD",
        "display": "15.6-inch FHD",
        "warranty": "1 year",
        "stock_demo": 5,
        "use": ["Office work", "Study", "Home use", "General business"]
    },
    {
        "sku": "TZ-LAP-006",
        "name": "Lenovo IdeaPad Slim 3",
        "category": "Laptop",
        "price_pkr": 150000,
        "cpu": "Intel Core i5 processor",
        "ram_gb": 8,
        "storage": "512 GB SSD",
        "display": "15.6-inch FHD",
        "warranty": "1 year",
        "stock_demo": 4,
        "use": ["Office work", "Study", "Home use", "General business"]
    },

    # ---------------- MONITORS ----------------

    {
        "sku": "TZ-MON-001",
        "name": "Dell 24 Monitor",
        "category": "Monitor",
        "price_pkr": 42000,
        "cpu": "IPS display",
        "ram_gb": 0,
        "storage": "N/A",
        "display": "24-inch FHD",
        "warranty": "1 year",
        "stock_demo": 10,
        "use": ["Office work", "General business"]
    },

    # ---------------- PRINTERS ----------------

    {
        "sku": "TZ-PRN-001",
        "name": "HP LaserJet M111w",
        "category": "Printer",
        "price_pkr": 39500,
        "cpu": "Mono laser printer",
        "ram_gb": 0,
        "storage": "Wireless",
        "display": "Print only",
        "warranty": "1 year",
        "stock_demo": 7,
        "use": ["Printing", "General business", "Home use"]
    },
    {
        "sku": "TZ-PRN-002",
        "name": "Epson EcoTank L3250",
        "category": "Printer",
        "price_pkr": 72000,
        "cpu": "Ink tank multifunction printer",
        "ram_gb": 0,
        "storage": "Wireless",
        "display": "Print, scan and copy",
        "warranty": "1 year",
        "stock_demo": 4,
        "use": ["Printing", "Office work", "General business", "Home use"]
    },

    # ---------------- STORAGE DEVICES ----------------

    {
        "sku": "TZ-STO-001",
        "name": "SanDisk 64GB USB Flash Drive",
        "category": "Storage",
        "price_pkr": 1800,
        "cpu": "USB flash storage",
        "ram_gb": 0,
        "storage": "64 GB",
        "display": "USB connection",
        "warranty": "1 year",
        "stock_demo": 25,
        "use": ["Office work", "Study", "Home use", "General business"]
    },
    {
        "sku": "TZ-STO-002",
        "name": "Kingston 128GB USB Flash Drive",
        "category": "Storage",
        "price_pkr": 2800,
        "cpu": "USB flash storage",
        "ram_gb": 0,
        "storage": "128 GB",
        "display": "USB connection",
        "warranty": "1 year",
        "stock_demo": 20,
        "use": ["Office work", "Study", "Home use", "General business"]
    },
    {
        "sku": "TZ-STO-003",
        "name": "Portable 1TB External SSD",
        "category": "Storage",
        "price_pkr": 24500,
        "cpu": "External solid-state drive",
        "ram_gb": 0,
        "storage": "1 TB",
        "display": "USB connection",
        "warranty": "1 year",
        "stock_demo": 6,
        "use": ["Office work", "Programming", "Study", "General business"]
    },

    # ---------------- ACCESSORIES ----------------

    {
        "sku": "TZ-ACC-001",
        "name": "Logitech MK270 Keyboard & Mouse",
        "category": "Accessory",
        "price_pkr": 8500,
        "cpu": "Wireless combo",
        "ram_gb": 0,
        "storage": "N/A",
        "display": "Full-size",
        "warranty": "1 year",
        "stock_demo": 15,
        "use": ["Office work", "Study", "Home use", "General business"]
    },
    {
        "sku": "TZ-ACC-002",
        "name": "Logitech M185 Wireless Mouse",
        "category": "Accessory",
        "price_pkr": 3200,
        "cpu": "Wireless optical",
        "ram_gb": 0,
        "storage": "N/A",
        "display": "Compact",
        "warranty": "1 year",
        "stock_demo": 20,
        "use": ["Office work", "Study", "Home use", "General business"]
    },
    {
        "sku": "TZ-ACC-003",
        "name": "USB-C 65W Laptop Charger",
        "category": "Accessory",
        "price_pkr": 6000,
        "cpu": "65W USB-C",
        "ram_gb": 0,
        "storage": "N/A",
        "display": "Universal*",
        "warranty": "3 months",
        "stock_demo": 12,
        "use": ["Office work", "Study", "Home use", "General business"]
    },
    {
        "sku": "TZ-ACC-004",
        "name": "HDMI Cable 2 Metre",
        "category": "Accessory",
        "price_pkr": 1500,
        "cpu": "HDMI connection",
        "ram_gb": 0,
        "storage": "N/A",
        "display": "2 metre cable",
        "warranty": "3 months",
        "stock_demo": 30,
        "use": ["Office work", "Study", "Home use", "General business"]
    },
    {
        "sku": "TZ-ACC-005",
        "name": "USB-C 6-in-1 Hub",
        "category": "Accessory",
        "price_pkr": 7500,
        "cpu": "Multiport USB-C hub",
        "ram_gb": 0,
        "storage": "N/A",
        "display": "6 connection ports",
        "warranty": "6 months",
        "stock_demo": 10,
        "use": ["Office work", "Programming", "Study", "General business"]
    },
    {
        "sku": "TZ-ACC-006",
        "name": "Laptop Carry Bag",
        "category": "Accessory",
        "price_pkr": 3500,
        "cpu": "Protective carrying bag",
        "ram_gb": 0,
        "storage": "N/A",
        "display": "Fits selected laptop sizes",
        "warranty": "3 months",
        "stock_demo": 15,
        "use": ["Office work", "Study", "Home use", "General business"]
    },

    # ---------------- PERIPHERALS ----------------

    {
        "sku": "TZ-PER-001",
        "name": "Logitech C270 HD Webcam",
        "category": "Peripheral",
        "price_pkr": 9500,
        "cpu": "USB webcam",
        "ram_gb": 0,
        "storage": "N/A",
        "display": "HD video",
        "warranty": "1 year",
        "stock_demo": 8,
        "use": ["Office work", "Study", "General business"]
    },
    {
        "sku": "TZ-PER-002",
        "name": "Bluetooth Wireless Mouse",
        "category": "Peripheral",
        "price_pkr": 2800,
        "cpu": "Bluetooth optical mouse",
        "ram_gb": 0,
        "storage": "N/A",
        "display": "Wireless",
        "warranty": "6 months",
        "stock_demo": 18,
        "use": ["Office work", "Study", "Home use", "General business"]
    },

]

# ==========================================================
# CATEGORY-SPECIFIC PRODUCT DETAILS
# Fictional demonstration specifications
# ==========================================================

PRODUCT_DETAILS = {
    "TZ-LAP-001": {
        "processor": "Intel Core i5-1335U",
        "storage_gb": 512,
        "screen_size": 14,
        "resolution": "FHD",
    },
    "TZ-LAP-002": {
        "processor": "Intel Core i5-1235U",
        "storage_gb": 512,
        "screen_size": 15.6,
        "resolution": "FHD",
    },
    "TZ-LAP-003": {
        "processor": "Intel Core i5-1334U",
        "storage_gb": 512,
        "screen_size": 15.6,
        "resolution": "FHD",
    },
    "TZ-LAP-004": {
        "processor": "Intel Core i5-1235U",
        "storage_gb": 512,
        "screen_size": 15.6,
        "resolution": "FHD",
    },
    "TZ-LAP-005": {
        "processor": "Intel Core i5 processor",
        "storage_gb": 512,
        "screen_size": 15.6,
        "resolution": "FHD",
    },
    "TZ-LAP-006": {
        "processor": "Intel Core i5 processor",
        "storage_gb": 512,
        "screen_size": 15.6,
        "resolution": "FHD",
    },

    "TZ-MON-001": {
        "screen_size": 24,
        "resolution": "FHD",
        "panel_type": "IPS",
    },

    "TZ-PRN-001": {
        "printer_type": "Laser",
        "wireless": True,
        "functions": ["Print"],
        "colour": "Monochrome",
    },
    "TZ-PRN-002": {
        "printer_type": "Ink tank",
        "wireless": True,
        "functions": ["Print", "Scan", "Copy"],
        "colour": "Colour",
    },

    "TZ-STO-001": {
        "capacity_gb": 64,
        "connection_type": "USB",
        "storage_type": "Flash drive",
    },
    "TZ-STO-002": {
        "capacity_gb": 128,
        "connection_type": "USB",
        "storage_type": "Flash drive",
    },
    "TZ-STO-003": {
        "capacity_gb": 1000,
        "connection_type": "USB",
        "storage_type": "External SSD",
    },

    "TZ-ACC-001": {
        "accessory_type": "Keyboard and mouse combo",
        "connection_type": "Wireless USB receiver",
    },
    "TZ-ACC-002": {
        "accessory_type": "Mouse",
        "connection_type": "Wireless USB receiver",
    },
    "TZ-ACC-003": {
        "accessory_type": "Laptop charger",
        "connection_type": "USB-C",
    },
    "TZ-ACC-004": {
        "accessory_type": "Cable",
        "connection_type": "HDMI",
    },
    "TZ-ACC-005": {
        "accessory_type": "USB hub",
        "connection_type": "USB-C",
    },
    "TZ-ACC-006": {
        "accessory_type": "Laptop bag",
        "connection_type": "N/A",
    },

    "TZ-PER-001": {
        "peripheral_type": "Webcam",
        "connection_type": "USB",
        "wireless": False,
    },
    "TZ-PER-002": {
        "peripheral_type": "Mouse",
        "connection_type": "Bluetooth",
        "wireless": True,
    },
}


# Add the relevant details to each product.
# Fields that do not apply to a product are simply omitted.

for product in PRODUCTS:
    product.update(
        PRODUCT_DETAILS.get(product["sku"], {})
    )
