% Signal Filtering & FFT Spectral Analysis
fs = 1000;                    % Sampling frequency (Hz)
t = 0:1/fs:1-1/fs;            % 1 second time vector
clean_sig = sin(2*pi*15*t) + 0.5*sin(2*pi*40*t);
noisy_sig = clean_sig + 0.8*sin(2*pi*180*t) + 0.3*randn(size(t));

% 4th-order Butterworth low-pass filter (cutoff 60 Hz)
[b, a] = butter(4, 60/(fs/2), 'low');
filtered_sig = filtfilt(b, a, noisy_sig);

fprintf('Raw RMS error: %.4f\n', rms(noisy_sig - clean_sig));
fprintf('Filtered RMS error: %.4f\n', rms(filtered_sig - clean_sig));
