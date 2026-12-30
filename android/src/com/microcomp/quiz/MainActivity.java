package com.microcomp.quiz;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.SharedPreferences;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.ViewGroup;
import android.webkit.JavascriptInterface;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;


/**
 * 单 Activity 的离线 WebView 容器：页面与题库全部来自 assets，不依赖网络。
 */
public final class MainActivity extends Activity {
    private static final String START_URL = "file:///android_asset/index.html";
    private static final String ASSET_PREFIX = "file:///android_asset/";
    private static final int PAGE_BG = Color.rgb(243, 245, 249);

    private WebView webView;
    private boolean backPending;
    private SharedPreferences quizPrefs;

    @SuppressLint({"SetJavaScriptEnabled", "AddJavascriptInterface"})
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().setStatusBarColor(Color.WHITE);
        quizPrefs = getSharedPreferences("quiz_state", MODE_PRIVATE);

        FrameLayout root = new FrameLayout(this);
        root.setBackgroundColor(PAGE_BG);

        webView = new WebView(this);
        webView.setBackgroundColor(PAGE_BG);
        webView.setOverScrollMode(View.OVER_SCROLL_NEVER);
        root.addView(webView, new FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.MATCH_PARENT));

        configureWebView(webView);
        setContentView(root);

        if (savedInstanceState == null || webView.restoreState(savedInstanceState) == null) {
            webView.loadUrl(START_URL);
        }
    }

    @SuppressLint("SetJavaScriptEnabled")
    @SuppressWarnings("deprecation")
    private void configureWebView(WebView view) {
        WebSettings settings = view.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        

        // 仅允许加载 APK 内置的本地资源。
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setAllowFileAccessFromFileURLs(false);
        settings.setAllowUniversalAccessFromFileURLs(false);
        settings.setBlockNetworkLoads(true);

        settings.setMediaPlaybackRequiresUserGesture(true);
        settings.setBuiltInZoomControls(true);
        settings.setDisplayZoomControls(false);
        settings.setSupportZoom(true);
        settings.setDefaultTextEncodingName("UTF-8");

        // 保留页面自己的明/暗主题，不额外套用系统强制深色。
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
            settings.setAlgorithmicDarkeningAllowed(false);
        } else if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            settings.setForceDark(WebSettings.FORCE_DARK_OFF);
        }

        view.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest request) {
                return !isLocalAsset(request.getUrl());
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView v, String url) {
                return !isLocalAsset(Uri.parse(url));
            }
        });
        view.addJavascriptInterface(new QuizBridge(), "AndroidQuiz");
    }

    private static boolean isLocalAsset(Uri uri) {
        return uri != null && uri.toString().startsWith(ASSET_PREFIX);
    }

    /**
     * 让网页中的导出按钮可以将 JSON 同步写入系统剪贴板。
     * 直接在桥接线程调用系统服务，避免同步 JS 调用与主线程相互等待。
     */
    public final class QuizBridge {
        /**
         * 读取原生保存的刷题进度。用 commit 同步落盘，
         * 进程随后被强制停止也不会丢掉刚刚产生的答题记录。
         */
        @JavascriptInterface
        public String loadState() {
            return quizPrefs.getString("state_json", "");
        }

        @JavascriptInterface
        public boolean saveState(String json) {
            if (json == null || json.isEmpty()) {
                return false;
            }
            return quizPrefs.edit().putString("state_json", json).commit();
        }

        @JavascriptInterface
        public boolean copyText(final String text) {
            if (text == null || text.isEmpty()) {
                return false;
            }
            try {
                ClipboardManager manager = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
                if (manager == null) return false;
                manager.setPrimaryClip(ClipData.newPlainText("刷题进度备份", text));
                return true;
            } catch (RuntimeException e) {
                return false;
            }
        }

        @JavascriptInterface
        public void setDarkBars(final boolean dark) {
            runOnUiThread(() -> {
                if (isFinishing() || isDestroyed()) return;
                View decor = getWindow().getDecorView();
                int flags = decor.getSystemUiVisibility();
                int mask = View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR;
                int color = dark ? Color.rgb(23, 33, 52) : Color.WHITE;
                getWindow().setStatusBarColor(color);
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                    mask |= View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR;
                    getWindow().setNavigationBarColor(color);
                }
                decor.setSystemUiVisibility(dark ? flags & ~mask : flags | mask);
            });
        }
    }

    @SuppressWarnings("deprecation")
    @Override
    public void onBackPressed() {
        final WebView view = webView;
        if (view == null) {
            super.onBackPressed();
            return;
        }
        if (backPending) {
            return;
        }
        backPending = true;
        // 网页先关弹层，再退出答题/成绩页回到首页；首页返回 false，由原生结束 Activity。
        view.evaluateJavascript(
                "(function(){try{return !!(window.__handleAndroidBack && window.__handleAndroidBack());}"
                        + "catch(e){return false;}})()",
                value -> {
                    backPending = false;
                    if (!"true".equals(value)) {
                        finish();
                    }
                });
    }

    @Override
    protected void onSaveInstanceState(Bundle outState) {
        if (webView != null) {
            webView.saveState(outState);
        }
        super.onSaveInstanceState(outState);
    }

    @Override
    protected void onPause() {
        if (webView != null) {
            webView.onPause();
        }
        super.onPause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (webView != null) {
            webView.onResume();
        }
    }

    @Override
    protected void onDestroy() {
        if (webView != null) {
            webView.removeJavascriptInterface("AndroidQuiz");
            webView.stopLoading();
            webView.destroy();
            webView = null;
        }
        super.onDestroy();
    }
}
