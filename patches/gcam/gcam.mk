# BSG GCam 9.2 (org.codeaurora.snapcam) + OnePlus 8T XML config
PRODUCT_SOONG_NAMESPACES += \
    vendor/oneplus/gcam

PRODUCT_PACKAGES += \
    BSGCamera

PRODUCT_COPY_FILES += \
    vendor/oneplus/gcam/prebuilt/MGC-9.2-OP8T.xml:$(TARGET_COPY_OUT_PRODUCT)/etc/gcam/MGC-9.2-OP8T.xml
