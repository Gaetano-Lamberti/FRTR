% Example 4.3 - rates by finite differences
t  = [0 .5 1 1.5 2 3 4 6 8 10]';
CA = [1 .806 .663 .571 .493 .381 .287 .173 .107 .065]';
CB = [1 .811 .711 .640 .598 .552 .530 .498 .480 .477]';
bw = -diff(CA)./diff(t);             % backward, at t(2:end)
fw = bw;                             % forward,  at t(1:end-1)
dm = t(2:end-1) - t(1:end-2);  dp = t(3:end) - t(2:end-1);
ce = (dp.*bw(1:end-1) + dm.*fw(2:end))./(dm + dp);  % Eq. (4.8)
k1 = ce./(CA(2:end-1).*CB(2:end-1));
fprintf(' %.3f', ce), disp(' '), fprintf(' %.2f', k1), disp(' ')
fprintf('mean k1 = %.3f L/(mol min)\n', mean(k1))
