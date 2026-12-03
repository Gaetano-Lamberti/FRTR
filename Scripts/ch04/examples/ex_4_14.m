% Example 4.14 - reversible first order A = R, KC = 3
t  = [0 1 2 3 4 6 8 10 13 16 20]';
CA = [24.06 20.68 18.21 15.80 13.94 11.51 9.74 8.36 7.30 7.03 6.24]';
CA0 = 24.06;  KC = 3;
xi = CA0 - CA;  xie = KC/(1 + KC)*CA0;      % xi/V
ok = xi/xie < 0.98;                         % drop the last point
G  = -log(1 - xi(ok)/xie);                  % Eq. (4.36)
s  = (t(ok)'*G)/(t(ok)'*t(ok));             % kf + kb
fprintf('integral: kf = %.3f, kb = %.3f\n', s*KC/(1 + KC), s/(1 + KC))
r = -cdiff(t, CA);      % differential
k = [CA(2:end-1), -xi(2:end-1)] \ r;        % r = kf CA - kb CR
fprintf('differential: kf = %.3f, kb = %.3f, KC = %.2f\n', ...
        k(1), k(2), k(1)/k(2))

function d = cdiff(t, y)          % centered differences, Eq. (4.8)
dm = t(2:end-1) - t(1:end-2);  dp = t(3:end) - t(2:end-1);
d = (dp.*(y(2:end-1) - y(1:end-2))./dm ...
     + dm.*(y(3:end) - y(2:end-1))./dp)./(dm + dp);
end
