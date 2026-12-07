import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class CommittedProfileTests(unittest.TestCase):
    def test_source_entrypoints_apply_profile(self):
        self.assertIn("mod build_profile;", (ROOT / "src/lib.rs").read_text(encoding="utf-8"))
        self.assertIn(
            "crate::build_profile::apply();",
            (ROOT / "src/common.rs").read_text(encoding="utf-8"),
        )

    def test_locked_profile_values(self):
        profile = (ROOT / "src/build_profile.rs").read_text(encoding="utf-8")
        self.assertIn('PRODUCT_NAME: &str = "wkaite todesk"', profile)
        self.assertIn('SERVER_HOST: &str = "220.154.11.66"', profile)
        self.assertIn('RELAY_HOST: &str = "220.154.11.66"', profile)
        self.assertIn('OPTION_REGISTER_DEVICE.into(), "N".into()', profile)
        self.assertIn('OPTION_HIDE_SERVER_SETTINGS.into(), "Y".into()', profile)
        self.assertIn('INPUT_METHODS: &[&str] = &["keyboard", "mouse", "clipboard", "file-transfer"]', profile)
        for key in ("OPTION_ENABLE_KEYBOARD", "OPTION_ENABLE_CLIPBOARD", "OPTION_ENABLE_FILE_TRANSFER"):
            self.assertIn(key, profile)
        self.assertIn('OPTION_HIDE_HELP_CARDS.into(), "Y".into()', profile)

    def test_android_public_identity(self):
        gradle = (ROOT / "flutter/android/app/build.gradle").read_text(encoding="utf-8")
        manifest = (ROOT / "flutter/android/app/src/main/AndroidManifest.xml").read_text(
            encoding="utf-8"
        )
        self.assertIn('applicationId "com.wkaite.remote"', gradle)
        self.assertIn('android:label="wkaite todesk"', manifest)

    def test_windows_public_branding(self):
        wxl = (ROOT / "res/msi/Package/Language/Package.en-us.wxl").read_text(
            encoding="utf-8-sig"
        )
        self.assertIn('<String Id="SC_Client" Value="wkaite todesk" />', wxl)
        self.assertIn('<String Id="SC_Client_Tray" Value="wkaite todesk Tray" />', wxl)
        self.assertNotIn("translate('About RustDesk')", (
            ROOT / "flutter/lib/desktop/pages/desktop_setting_page.dart"
        ).read_text(encoding="utf-8"))
        self.assertNotIn(
            "Powered by RustDesk",
            (ROOT / "flutter/lib/common.dart").read_text(encoding="utf-8"),
        )
        self.assertNotIn(
            '("powered_by_me", "由 RustDesk 提供支持")',
            (ROOT / "src/lang/cn.rs").read_text(encoding="utf-8"),
        )
        portable = (ROOT / "libs/portable/Cargo.toml").read_text(encoding="utf-8")
        self.assertIn('ProductName = "wkaite todesk"', portable)
        self.assertIn('OriginalFilename = "wkaite-todesk.exe"', portable)
        self.assertNotIn('FileDescription = "RustDesk Remote Desktop"', portable)

    def test_linux_package_layout_is_branded(self):
        build = (ROOT / "build.py").read_text(encoding="utf-8")
        self.assertIn("Package: wkaite-todesk", build)
        self.assertIn("tmpdeb/usr/share/wkaite-todesk", build)
        self.assertIn("tmpdeb/usr/share/wkaite-todesk/wkaite-todesk", build)
        self.assertIn("files/systemd/wkaite-todesk.service", build)
        service = (ROOT / "res/rustdesk.service").read_text(encoding="utf-8")
        self.assertIn("ExecStart=/usr/bin/wkaite-todesk --service", service)
        postinst = (ROOT / "res/DEBIAN/postinst").read_text(encoding="utf-8")
        self.assertIn("/usr/share/wkaite-todesk/wkaite-todesk", postinst)
        desktop = (ROOT / "res/rustdesk.desktop").read_text(encoding="utf-8")
        self.assertIn("Name=wkaite todesk", desktop)
        self.assertIn("Exec=wkaite-todesk %u", desktop)
        self.assertIn("StartupWMClass=com.wkaite.remote", desktop)
        cmake = (ROOT / "flutter/linux/CMakeLists.txt").read_text(encoding="utf-8")
        self.assertIn('set(APPLICATION_ID "com.wkaite.remote")', cmake)
        try:
            from PIL import Image
        except ImportError:
            pass
        else:
            for relative in ("flutter/assets/icon.png", "res/icon.png", "res/tray-icon.ico"):
                with Image.open(ROOT / relative) as image:
                    self.assertEqual(image.mode, "RGBA", relative)

    def test_windows_upgrade_identity_and_legacy_cleanup(self):
        preprocess = (ROOT / "res/msi/preprocess.py").read_text(encoding="utf-8")
        self.assertIn('default="RustDesk"', preprocess)
        self.assertIn('uuid.uuid5(uuid.NAMESPACE_OID, args.upgrade_code_name + ".exe")', preprocess)
        exports = (ROOT / "res/msi/CustomActions/CustomActions.def").read_text(
            encoding="utf-8"
        )
        self.assertIn("RemoveLegacyShortcuts", exports)
        custom_actions = (
            ROOT / "res/msi/Package/Fragments/CustomActions.wxs"
        ).read_text(encoding="utf-8")
        self.assertIn('Id="RemoveLegacyShortcuts"', custom_actions)
        package = (ROOT / "res/msi/Package/Components/RustDesk.wxs").read_text(
            encoding="utf-8"
        )
        self.assertIn('Action="RemoveLegacyShortcuts"', package)


if __name__ == "__main__":
    unittest.main()
