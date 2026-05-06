package com.example.newlayout;

import android.os.Bundle;
import android.widget.Button;
import android.widget.Toast;
import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {

    Button btnTop, btnBottom;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        btnTop = findViewById(R.id.btnTop);
        btnBottom = findViewById(R.id.btnBottom);

        btnTop.setOnClickListener(v ->
                Toast.makeText(MainActivity.this, "Top Button Clicked", Toast.LENGTH_SHORT).show());

        btnBottom.setOnClickListener(v ->
                Toast.makeText(MainActivity.this, "Bottom Button Clicked", Toast.LENGTH_SHORT).show());
    }
}
