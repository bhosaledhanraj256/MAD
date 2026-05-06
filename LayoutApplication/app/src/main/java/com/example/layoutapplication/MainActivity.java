package com.example.layoutapplication;

import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.Toast;

import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {

    EditText etName, etRoll, etClass, etPhone;
    Button btnSubmit;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        etName = findViewById(R.id.etName);
        etRoll = findViewById(R.id.etRoll);
        etClass = findViewById(R.id.etClass);
        etPhone = findViewById(R.id.etPhone);
        btnSubmit = findViewById(R.id.btnSubmit);

        btnSubmit.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                String name = etName.getText().toString().trim();
                String roll = etRoll.getText().toString().trim();
                String sclass = etClass.getText().toString().trim();
                String phone = etPhone.getText().toString().trim();

                if(name.isEmpty()){
                    etName.setError("Enter name");
                    etName.requestFocus();
                }
                else if(roll.isEmpty()){
                    etRoll.setError("Enter roll number");
                    etRoll.requestFocus();
                }
                else if(sclass.isEmpty()){
                    etClass.setError("Enter class");
                    etClass.requestFocus();
                }
                else if(phone.isEmpty()){
                    etPhone.setError("Enter phone number");
                    etPhone.requestFocus();
                }
                else {
                    Toast.makeText(MainActivity.this,
                            "Student Added:\nName: " + name +
                                    "\nRoll: " + roll +
                                    "\nClass: " + sclass +
                                    "\nPhone: " + phone,
                            Toast.LENGTH_LONG).show();

                    etName.setText("");
                    etRoll.setText("");
                    etClass.setText("");
                    etPhone.setText("");
                }
            }
        });
    }
}
