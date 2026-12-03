% Example 4.16 - homogeneous catalysis, k_obs = k1 + k2 CC
t  = [0 4 8 12 16 20 25 30 40]';
CC = [0 .005 .010 .020]';                   % mol/L
CA = [1 .921 .850 .782 .721 .681 .607 .549 .453
      1 .838 .695 .585 .492 .407 .330 .264 .164
      1 .760 .576 .428 .324 .244 .167 .121 .064
      1 .617 .383 .238 .142 .095 .051 .025 .002]';
kobs = zeros(4, 1);
for j = 1:4                                 % one run at a time
    ok = CA(:,j) > 0.05;                    % detection limit
    G  = log(1./CA(ok,j));                  % CA0 = 1
    kobs(j) = (t(ok)'*G)/(t(ok)'*t(ok));
end
P = polyfit(CC, kobs, 1);                   % Eq. (4.38)
fprintf(' %.4f', kobs), disp(' ')
fprintf('k1 = %.4f 1/min, k2 = %.2f L/(mol min)\n', P(2), P(1))
