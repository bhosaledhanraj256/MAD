package com.example.input_controls;

import androidx.appcompat.app.AppCompatActivity;
import android.os.Bundle;
import android.view.View;
import android.widget.CheckBox;
import android.widget.RadioButton;
import android.widget.RadioGroup;
import android.widget.TextView;
import android.widget.ToggleButton;

public class MainActivity extends AppCompatActivity {

    ToggleButton togglebutton;
    TextView textview;
    CheckBox checkBox;
    RadioGroup radioGroup;
    RadioButton radioButton;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        togglebutton = findViewById(R.id.toggleButton);
        textview = findViewById(R.id.textView);
        checkBox = findViewById(R.id.checkBox);
        radioGroup = findViewById(R.id.radioGroup);
    }

    public void onToggleClick(View view) {
        if(togglebutton.isChecked()){
            textview.setText("Toggle Button is ON");
        } else {
            textview.setText("Toggle Button is OFF");
        }
    }

    public void checkButton(View view){
        if(checkBox.isChecked()){
            textview.setText("CheckBox Selected");
        } else{
            textview.setText("CheckBox Unselected");
        }
    }

    public void radioButtonClick(View view){
        int selectedId = radioGroup.getCheckedRadioButtonId();
        radioButton = findViewById(selectedId);
        textview.setText("Selected: " + radioButton.getText());
    }
}